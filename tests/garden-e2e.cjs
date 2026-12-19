// Run against the local Compose stack with Node and Playwright:
// node tests/garden-e2e.cjs. Creates two disposable local accounts.
const { chromium } = require('playwright')
const { randomUUID } = require('node:crypto')
const assert = require('node:assert/strict')
const origin = 'http://127.0.0.1:8080'
const tag = randomUUID().slice(0, 10)
const photo = n => require('node:path').join(__dirname,'../frontend/public/garden',n+'.jpg')
const button = (p, name) => p.getByRole('button', {name, exact:true})
const see = (p, text) => p.getByText(text, {exact:true}).first().waitFor()
const route = (p, hash) => p.goto(origin + '/login#' + hash)
const errors = []

async function register(browser, role) {
  const p = await browser.newPage()
  p.setDefaultTimeout(90000)
  p.on('pageerror', e => errors.push(e.message))
  await p.goto(origin + '/login')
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


async function plants(p) {
  const r = await p.request.get(origin+'/api/core/garden/')
  assert.equal(r.status(),200)
  return (await r.json()).plants
}
async function entry(p,day,note,image) {
  await p.getByText('+ Record care or growth').click()
  await fill(p,{day,note})
  if(image) await p.locator('[name=photo]').setInputFiles(photo(image))
  await click(p,'Save entry')
  await see(p,note)
}
async function confirm(p,name) {
  p.once('dialog',d=>d.accept())
  await click(p,name)
}
async function run(browser) {
  const p=await register(browser,'Gardener')
  const other=await register(browser,'Visitor')
  await route(p,'garden')
  await see(p,'explore suggestions')
  await click(p,'Add plant')
  await fill(p,{name:'Basil',variety:'Genovese',location:'Kitchen',planted:'2025-01-01'})
  await click(p,'Add plant')
  await see(p,'Genovese · Kitchen · Planted 2025-01-01')
  await p.getByText('Edit plant').click()
  await fill(p,{name:'Sweet basil',location:'Balcony'})
  await click(p,'Save changes')
  await tile(p,'Sweet basil').click()
  await p.reload()
  await see(p,'Genovese · Balcony · Planted 2025-01-01')
  const journal=p.url()
  const [plant]=await plants(p)
  assert.equal(plant.name,'Sweet basil')
  console.log('PASS desktop plant creation, editing and persistence')

  await entry(p,'2025-01-15','New leaves',14)
  await entry(p,'2025-01-05','First shoot',11)
  await entry(p,'2025-01-10','Added compost')
  await p.getByText('+ Record care or growth').click()
  await p.locator('[name=photo]').setInputFiles({
    name:'large.jpg', mimeType:'image/jpeg', buffer:Buffer.alloc(5242881)
  })
  await click(p,'Save entry')
  await see(p,'Choose a photo up to 5 MB.')
  await p.reload()
  await see(p,'Added compost')
  assert.deepEqual(await p.locator('article small').allTextContents(),['2025-01-15','2025-01-10','2025-01-05'])
  console.log('PASS journal dates, two photo uploads, text note and oversize rejection')

  const mobile=await browser.newPage({storageState:await p.context().storageState(),
    isMobile:true,hasTouch:true,viewport:{width:390,height:844}})
  mobile.on('pageerror',e=>errors.push(e.message))
  mobile.setDefaultTimeout(45000)
  await route(mobile,'garden')
  await tile(mobile,'Sweet basil').waitFor()
  const cover=await tile(mobile,'Sweet basil').locator('img').getAttribute('src')
  await click(mobile,'Section menu')
  await mobile.locator('a[href="#garden/gallery"]:visible').click()
  await tile(mobile,'Sweet basil').click()
  await mobile.locator('figure').nth(1).waitFor()
  assert.deepEqual(await mobile.locator('figcaption').allTextContents(),['2025-01-05','2025-01-15'])
  const photos=await mobile.locator('figure img').evaluateAll(images=>Promise.all(images.map(async img=>{
    await img.decode()
    return img.getAttribute('src')
  })))
  assert.equal(cover,photos[1])
  assert.notEqual(photos[0],photos[1])
  assert(await mobile.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
  console.log('PASS mobile gallery chronology, decoded photos and latest cover')
  await other.goto(journal)
  await see(other,'explore suggestions')
  assert.deepEqual(await plants(other),[])
  for(const path of photos) assert.equal((await other.request.get(origin+path)).status(),404)
  console.log('PASS separate account cannot view garden or photos')
  await mobile.close()

  await route(p,'garden/reminders/'+plant.id)
  await p.getByText('+ Set reminder').click()
  await fill(p,{task:'Water basil',due:'2025-01-01T10:00',interval:'2'})
  await click(p,'Save reminder')
  await p.locator('article b').waitFor()
  await p.getByText('Care due · 1').waitFor({timeout:125000})
  await click(p,'Notifications')
  await p.locator('dialog').getByText(/Water basil/).first().waitFor()
  await click(p,'Close')
  await click(p,'Mark done')
  await p.locator('article b').filter({hasText:/^Water basil$/}).waitFor()
  const [updated]=await plants(p)
  assert(updated.entries.some(e=>e.note==='Water basil'))
  assert(Date.parse(updated.reminders[0].due)>Date.now())
  assert(!updated.reminders[0].notified)
  console.log('PASS automatic due alert, notifications, repeat scheduling and care log')
  await p.getByText('Change reminder').click()
  await fill(p,{task:'Check soil',interval:'0',due:'2030-06-05T09:00'})
  await click(p,'Save reminder')
  await see(p,'Check soil')
  await click(p,'Mark done')
  await p.locator('article').waitFor({state:'detached'})
  await p.getByText('+ Set reminder').click()
  await fill(p,{task:'Cancel me'})
  await click(p,'Save reminder')
  await see(p,'Cancel me')
  await confirm(p,'Cancel reminder')
  await p.locator('article').waitFor({state:'detached'})
  await p.goto(journal)
  await see(p,'Check soil')
  await see(p,'Water basil')
  assert.equal((await plants(p))[0].reminders.length,0)
  console.log('PASS reminder editing, one-time completion and cancellation')
  const first=p.locator('article').filter({hasText:'First shoot'})
  p.once('dialog',d=>d.accept())
  await first.getByText('Delete entry').click()
  await first.waitFor({state:'detached'})
  assert.equal((await p.request.get(origin+photos[0])).status(),404)
  assert.equal((await p.request.get(origin+photos[1])).status(),200)
  await confirm(p,'Remove plant')
  await see(p,'explore suggestions')
  await p.reload()
  await see(p,'explore suggestions')
  assert.deepEqual(await plants(p),[])
  assert.equal((await p.request.get(origin+photos[1])).status(),404)
  assert.deepEqual(errors,[])
  console.log('PASS journal deletion, plant removal and photo access revocation')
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

