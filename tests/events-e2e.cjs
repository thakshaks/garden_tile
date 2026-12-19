// Run against the local Compose stack with Node and Playwright:
// node tests/events-e2e.cjs. Creates four disposable local accounts.
const { chromium } = require('playwright')
const { randomUUID } = require('node:crypto')
const assert = require('node:assert/strict')
const origin = 'http://127.0.0.1:8080'
const tag = randomUUID().slice(0, 10)
const club = 'Basil club ' + tag
const competition = 'Basil contest ' + tag
const fair = 'Private fair ' + tag
const button = (p, name) => p.getByRole('button', {name, exact:true})
const see = (p, text) => p.getByText(text, {exact:true}).first().waitFor()
const route = (p, hash) => p.goto(origin + '/login#' + hash)
const errors = []

async function register(browser, role) {
  const p = await browser.newPage(role === 'Guest' ? {
    viewport:{width:390,height:844}, isMobile:true, hasTouch:true
  } : {})
  p.setDefaultTimeout(90000)
  p.on('pageerror', e => errors.push(e.message))
  await p.goto(origin + (role === 'Organiser' ? '/organisation/login' : '/login'))
  await button(p, 'Create account').click()
  await p.getByLabel('Display name').fill(role)
  await p.getByLabel('Email address').fill(role + tag + '@example.com')
  await p.getByLabel('Password').fill(randomUUID() + 'Aa1!')
  await button(p, 'Create account').click()
  await p.locator('.avatar, [role=alert]').first().waitFor()
  if(await p.getByRole('alert').count()) throw Error(await p.getByRole('alert').innerText())
  return p
}


const click = (p,name) => button(p,name).click()
const tile = (p,name) => p.locator('a.tile').filter({has:p.getByText(name,{exact:true})})
async function fill(p, fields) {
  for (const [key,value] of Object.entries(fields))
    await p.locator('[name="'+key+'"]:visible').fill(value)
}

async function calendar(p, path='events') {
  const response = p.waitForResponse(r=>r.url()===origin+'/api/core/events/' && r.request().method()==='GET')
  await p.goto(origin+'/?run='+randomUUID()+'#'+path)
  const result = await response
  assert.equal(result.status(),200)
  return (await result.json()).events
}

async function publish(p,title) {
  const personal = title===fair
  await calendar(p)
  await click(p,'Create event')
  const day = new Date(Date.now()+7*86400000).toISOString().slice(0,10)
  await fill(p,{title,start:day+'T10:00',end:day+'T12:00',venue:'Test garden',details:'Bring a basil plant.'})
  await p.getByLabel('Event type').selectOption(personal?'Fair':'Competition')
  if(personal) await p.getByLabel(club).check()
  else {
    await p.getByLabel('Invitation design').selectOption('Harvest')
    await fill(p,{lat:'18.52',lon:'73.85'})
  }
  await click(p,personal?'Send invitations':'Publish event')
  const card=tile(p,title)
  await card.waitFor()
  return (await card.getAttribute('href')).slice(1)
}

async function poster(p,title) {
  await p.getByText('View poster').click()
  const canvas=p.locator('article canvas')
  await canvas.waitFor()
  assert((await canvas.getAttribute('aria-label')).startsWith(title+' at Test garden on '))
  const image=await canvas.evaluate(c=>c.toDataURL().split(',')[1])
  const bytes=Buffer.from(image,'base64')
  assert.equal(bytes.readUInt32BE(16),900)
  assert.equal(bytes.readUInt32BE(20),1080)
  assert(bytes.length>15000)
  if(title===fair) {
    assert.equal(await button(p,'Download poster').count(),0)
  } else {
    const download=p.waitForEvent('download')
    await click(p,'Download poster')
    const file=await download
    assert.deepEqual(await require('node:fs/promises').readFile(await file.path()),bytes)
  }
}

async function cancel(p,path) {
  await calendar(p,path)
  p.once('dialog',d=>d.accept())
  await click(p,'Cancel event')
  await p.waitForURL('**#events/Hosting')
}
async function hidden(p,path,title) {
  const items=await calendar(p,path)
  assert(!items.some(e=>e.title===title))
  await see(p,'No upcoming events here yet.')
}

async function run(browser) {
  const org=await register(browser,'Organiser')
  const host=await register(browser,'Host')
  const [guest,visitor]=await Promise.all(['Guest','Visitor'].map(role=>register(browser,role)))
  await route(host,'community')
  await click(host,'Create group')
  await host.getByLabel('Group name').fill(club)
  await click(host,'Create group')
  await tile(host,club).click()
  const group=host.url()
  await host.getByLabel('Member email').fill('Guest'+tag+'@example.com')
  await click(host,'Invite member')
  await see(host,'Guest · invited')
  const privatePath=await publish(host,fair)
  await hidden(visitor,privatePath,fair)
  await hidden(guest,privatePath,fair)
  console.log('PASS group invitation restricted before acceptance')
  await route(guest,'community')
  await click(guest,'Accept')
  await tile(guest,club).waitFor()
  await calendar(guest,'events/Invitations')
  await tile(guest,fair).click()
  await poster(guest,fair)
  await click(guest,'Register')
  await see(guest,'1 registered')
  await calendar(guest,'events/Going')
  await tile(guest,fair).click()
  await click(guest,'Withdraw')
  await see(guest,'0 registered')
  console.log('PASS mobile invitations, private poster, Going and withdrawal')

  const publicPath=await publish(org,competition)
  await calendar(guest,publicPath)
  await see(guest,'Bring a basil plant.')
  await poster(guest,competition)
  console.log('PASS public competition and exact downloaded PNG')
  await guest.getByText('Forward poster to group').click()
  await click(guest,club)
  await see(guest,'Poster shared with group.')
  await click(guest,'Register')
  await see(guest,'1 registered')
  const events=await calendar(visitor,publicPath)
  const contest=events.find(e=>e.title===competition)
  assert(contest.public && contest.count===1)
  assert.deepEqual(contest.guests,[])
  assert.equal(await button(visitor,'Edit').count(),0)
  await host.goto(group)
  await host.getByText('View group posts',{exact:false}).click()
  await tile(host,competition).waitFor()
  await tile(host,fair).waitFor()
  console.log('PASS public registration, attendee privacy and group feed forwarding')
  await calendar(org,publicPath)
  await org.getByText('Participants',{exact:true}).click()
  await see(org,'Guest')
  await click(org,'Edit')
  await fill(org,{venue:'Updated garden'})
  await click(org,'Update event')
  await tile(org,competition).waitFor()
  await calendar(guest,publicPath)
  await see(guest,'Hosted by Organiser · Updated garden')
  await see(guest,'1 registered')
  console.log('PASS organiser roster and venue edit with registration retained')
  await cancel(org,publicPath)
  await hidden(guest,publicPath,competition)
  await host.goto(group)
  host.once('dialog',d=>d.accept())
  await click(host,'Remove')
  await host.getByText('Guest · contributor').waitFor({state:'detached'})
  await hidden(guest,privatePath,fair)
  await cancel(host,privatePath)
  await hidden(host,privatePath,fair)
  await host.goto(group)
  host.once('dialog',d=>d.accept())
  await click(host,'Delete group')
  await see(host,'My communities')
  assert.deepEqual(errors,[])
  console.log('PASS removal, cancellation and group cleanup')
}

async function main() {
  const browser = await chromium.launch({channel:process.env.E2E_CHANNEL || 'msedge'})
  try { await run(browser) } catch (error) {
    for (const ctx of browser.contexts()) {
      for (const p of ctx.pages()) console.error(p.url(), await p.locator('h1').allTextContents())
    }
    throw error
  } finally { await browser.close() }
}
main().catch(error => { console.error(error); process.exitCode = 1 })

