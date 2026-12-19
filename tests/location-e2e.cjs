// Run against the local Compose stack with Node and Playwright:
// node tests/location-e2e.cjs. Creates four disposable local accounts.
const { chromium } = require('playwright')
const { randomUUID } = require('node:crypto')
const assert = require('node:assert/strict')
const origin = 'http://127.0.0.1:8080'
const tag = randomUUID().slice(0, 10)
const button = (p, name) => p.getByRole('button', {name, exact:true})
const see = (p, text) => p.getByText(text, {exact:true}).first().waitFor()
const route = (p, hash) => p.goto(origin + '/login#' + hash)
const errors = []

async function register(browser, role) {
  const p = await browser.newPage(role==='Viewer' ? {
    viewport:{width:390,height:844},isMobile:true,hasTouch:true,
    permissions:['geolocation'],geolocation:{latitude:18.5231,longitude:73.8512}
  } : {})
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

const areaApi=origin+'/api/core/location/'
async function action(p,url,label) {
  const waiting=p.waitForResponse(r=>r.url()===url && r.request().method()==='POST')
  await click(p,label)
  const response=await waiting
  const data=await response.json()
  if(!response.ok()) throw Error(label+' '+response.status()+' '+data.error)
  return data
}
async function nearby(p) {
  const waiting=p.waitForResponse(r=>r.url()===areaApi && r.request().method()==='GET')
  await p.goto(origin+'/?run='+randomUUID()+'#garden/nearby')
  const r=await waiting
  assert(r.ok())
  return r.json()
}
async function save(p,radius,share) {
  await p.getByLabel('Search radius').selectOption(String(radius))
  await p.getByLabel(/Include my garden/).setChecked(share)
  const data=await action(p,areaApi,'Save area and preferences')
  assert.equal(data.area.radius,radius)
  assert.equal(data.area.share,share)
  assert(!('growers' in data))
  return data
}
async function clear(p) {
  const data=await action(p,areaApi,'Forget area and stop sharing')
  assert.equal(data.area,null)
  await see(p,'Area and sharing preference removed.')
}
async function suggest(p) {
  const data=await action(p,origin+'/api/core/recommendations/','Suggest plants')
  assert(data.suggestions.length>0)
  await see(p,data.suggestions[0].name)
  assert(data.suggestions.every(s=>s.care && s.reasons.length))
  return data
}
async function grower(browser,n) {
  const p=await register(browser,'Grower'+n)
  await route(p,'garden')
  await see(p,'explore suggestions')
  await click(p,'Add plant')
  await fill(p,{name:'Tomato',location:'Private test spot '+tag})
  await click(p,'Add plant')
  await tile(p,'Tomato').waitFor()
  await nearby(p)
  await p.getByText('Enter coordinates manually').click()
  await fill(p,{lat:n===3?'18.55':'18.53',lon:'73.85'})
  await click(p,'Choose area')
  await save(p,5,n!==3)
  return p
}
async function cleanup(p) {
  if((await nearby(p)).area) await clear(p)
  for(const plant of await plants(p)) {
    await route(p,'garden/journal/'+plant.id)
    await see(p,plant.name)
    p.once('dialog',d=>d.accept())
    await click(p,'Remove plant')
    await see(p,'explore suggestions')
  }
  assert.equal((await plants(p)).length,0)
}
async function run(browser) {
  const p=await register(browser,'Viewer')
  const sessions=[p]
  try {
    await route(p,'garden/suggest')
    const general=await suggest(p)
    assert.equal(general.band,null)
    assert(general.warnings.some(w=>w.includes('No area saved')))
    await p.getByLabel('Growing space').selectOption('Indoor')
    const indoor=await suggest(p)
    assert.deepEqual(indoor.suggestions.map(s=>s.name).sort(),['Boston fern','Pothos','Spider plant'])
    await p.getByLabel('Growing space').selectOption('Outdoor')
    await p.getByLabel('Sunlight').selectOption('partial')
    await p.getByLabel('Growing conditions').selectOption('cool')
    const cool=await suggest(p)
    assert.equal(cool.band,'cool')
    assert(cool.suggestions.every(s=>s.reasons.includes('Part sun')))
    assert(cool.suggestions.some(s=>s.name==='Spinach'))
    console.log('PASS general, indoor, cool outdoor and part-sun rules')

    await nearby(p)
    await click(p,'Use my location')
    const saved=await save(p,5,false)
    assert.deepEqual([saved.area.lat,saved.area.lon],[18.52,73.85])
    assert.deepEqual((await nearby(p)).area,saved.area)
    await route(p,'garden/suggest')
    const baseline=await suggest(p)
    assert.equal(baseline.band,'warm')
    assert.equal(baseline.basis,'Tropical latitude estimate')
    assert.equal(baseline.suggestions[0].name,'Basil')
    console.log('PASS device coordinates rounded, persisted and used for warm balcony')
    for(let i=1;i<=3;i++) sessions.push(await grower(browser,i))
    const third=sessions[3]
    assert(!(await nearby(p)).trends.includes('tomato'))
    await save(third,5,true)
    const local=await nearby(p)
    assert(local.trends.includes('tomato'))
    assert(!('growers' in local) && !JSON.stringify(local).includes(tag))
    await see(p,'tomato')
    assert(!(await save(p,2,false)).trends.includes('tomato'))
    assert((await save(p,5,false)).trends.includes('tomato'))
    console.log('PASS sharing consent, three growers, radius and anonymous trends')
    await route(p,'garden/suggest')
    const top=(await suggest(p)).suggestions[0]
    assert.equal(top.name,'Cherry tomato')
    assert(top.reasons.includes('Popular nearby'))
    await p.locator('[name=area]').uncheck()
    const off=await suggest(p)
    assert.equal(off.area,null)
    assert(!off.suggestions.some(s=>s.reasons.includes('Popular nearby')))
    await p.locator('[name=area]').check()
    await suggest(p)
    await button(p,'+ Add to My Garden').first().click()
    await p.waitForURL('**#garden/journal/*')
    await p.reload()
    await see(p,top.name)
    const [plant]=await plants(p)
    assert.equal(plant.location,'Balcony')
    assert.equal(plant.name,top.name)
    await route(p,'garden/suggest')
    await suggest(p)
    assert(await button(p,'In My Garden').isDisabled())
    console.log('PASS trend ranking, opt-out, add to garden and duplicate control')
    await save(third,5,false)
    assert(!(await nearby(p)).trends.includes('tomato'))
    await clear(p)
    assert.equal((await nearby(p)).area,null)
    console.log('PASS revoked sharing and forgotten location')
    assert.deepEqual(errors,[])
  } finally {
    for(const page of sessions) await cleanup(page)
  }
  console.log('PASS garden and location cleanup')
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

