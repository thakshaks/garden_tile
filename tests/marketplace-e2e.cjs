// Run against the local Compose stack with Node and Playwright:
// node tests/marketplace-e2e.cjs. Creates four disposable local accounts.
const { chromium } = require('playwright')
const { randomUUID } = require('node:crypto')
const assert = require('node:assert/strict')
const origin = 'http://127.0.0.1:8080'
const tag = randomUUID().slice(0, 10)
const club = 'Basil club ' + tag
const store = 'Test Nursery ' + tag
const product = 'Basil pot ' + tag
const produce = 'Tomatoes ' + tag
const photo = require('node:path').join(__dirname,'../frontend/public/garden/0.jpg')
const button = (p, name) => p.getByRole('button', {name, exact:true})
const see = (p, text) => p.getByText(text, {exact:true}).first().waitFor()
const route = (p, hash) => p.goto(origin + '/login#' + hash)
const errors = []

async function register(browser, role) {
  const p = await browser.newPage(role === 'Buyer' ? {
    viewport:{width:390,height:844}, isMobile:true, hasTouch:true
  } : {})
  p.setDefaultTimeout(45000)
  p.on('pageerror', e => errors.push(e.message))
  await p.goto(origin + (role === 'Seller' ? '/business/login' : '/login'))
  await button(p, 'Create account').click()
  await p.getByLabel('Display name').fill(role)
  await p.getByLabel('Email address').fill(role + tag + '@example.com')
  await p.getByLabel('Password').fill(randomUUID() + 'Aa1!')
  await button(p, 'Create account').click()
  await p.locator('.avatar').waitFor()
  return p
}


const click = (p,name) => button(p,name).click()
const tile = (p,name) => p.locator('a.tile').filter({has:p.getByText(name,{exact:true})})
async function fill(p, fields) {
  for (const [key,value] of Object.entries(fields))
    await p.locator('[name="'+key+'"]:visible').fill(value)
}
async function market(p, section='') {
  const request = p.waitForResponse(r => r.url() === origin+'/api/core/market/' && r.request().method()==='GET')
  await p.goto(origin + '/?check='+randomUUID()+'#market'+section)
  const response = await request
  assert.equal(response.status(),200)
  const data = await response.json()
  await p.locator('fieldset:enabled').first().waitFor()
  return data
}
async function area(p,lat) {
  await route(p,'garden/nearby')
  await p.getByText('Enter coordinates manually').click()
  await fill(p,{lat,lon:'73.85'})
  await click(p,'Choose area')
  await p.getByLabel('Search radius').selectOption('5')
  await click(p,'Save area and preferences')
  await see(p,'Area saved.')
}
async function listing(p,name) {
  await click(p,name===produce?'Place ad':'Add product')
  await fill(p,{name,price:'80',unit:name===produce?'kg':'pot'})
  await p.locator('[name=photo]').setInputFiles(photo)
  if(name===produce){
    await fill(p,{contact:'grower@example.com'})
    await p.getByLabel(club).check()
  }
  await click(p,'Save listing')
  await tile(p,name).waitFor()
}
async function removeListing(p,name) {
  await market(p,'/mine')
  await tile(p,name).click()
  p.once('dialog',d=>d.accept())
  await click(p,'Delete')
  await p.waitForURL('**#market/mine')
  assert(!(await market(p)).items.some(i=>i.name===name))
}
async function run(browser) {
  const [seller, grower, buyer, visitor] = await Promise.all(
    ['Seller','Grower','Buyer','Visitor'].map(role=>register(browser,role)))
  await market(seller)
  await click(seller,'Register store')
  await fill(seller,{name:store,address:'Test garden, Pune',contact:'seller@example.com',lat:'18.52',lon:'73.85'})
  await seller.locator('select[name=kind]').selectOption('nursery')
  await click(seller,'Save store')
  await tile(seller,store).waitFor()
  await listing(seller,product)
  console.log('PASS business registration, nursery and product with photo')
  await market(buyer,'/nursery')
  await buyer.getByLabel('Search catalogue').fill(tag)
  await tile(buyer,store).click()
  await see(buyer,'Test garden, Pune')
  await tile(buyer,product).click()
  await see(buyer,'Contact · seller@example.com')
  assert(await buyer.locator('article img').evaluate(async img=>{await img.decode();return img.naturalWidth>0}))
  assert.equal(await button(buyer,'Edit').count(),0)
  assert.equal(await button(buyer,'Delete').count(),0)
  console.log('PASS mobile nursery search, storefront, product photo, contact and buyer controls')

  await area(buyer,'18.53')
  const near=await market(buyer,'/near')
  const distance=near.stores.find(s=>s.name===store).km
  assert(distance>0 && distance<=5)
  await tile(buyer,product).waitFor()
  await area(buyer,'19.20')
  const far=await market(buyer,'/near')
  assert(!far.locationError)
  assert.equal(far.stores.find(s=>s.name===store).km,null)
  await buyer.getByLabel('Search catalogue').fill(tag)
  await see(buyer,'No nearby products. Check your saved area in Nearby.')
  console.log('PASS 5 km filter, nearby distance',distance,'km, distant nursery excluded')

  await tile(seller,product).click()
  await click(seller,'Edit')
  await fill(seller,{price:'95'})
  await seller.locator('[name=available]').uncheck()
  await click(seller,'Save listing')
  await tile(seller,product).getByText(/Out of stock/).waitFor()
  await market(buyer)
  await buyer.getByLabel('Search catalogue').fill(product)
  await tile(buyer,product).getByText(/₹95/).waitFor()
  await buyer.getByLabel('In stock only').check()
  await see(buyer,'No matching products yet.')
  console.log('PASS price and stock changes visible to shopper')
  await removeListing(seller,product)
  await click(seller,'Manage store')
  await seller.locator('[name=active]').uncheck()
  await click(seller,'Save store')
  await see(seller,'Hidden')
  assert(!(await market(visitor)).stores.some(s=>s.name===store))
  console.log('PASS product deletion and unpublishing nursery')

  await route(grower,'community')
  await click(grower,'Create group')
  await grower.getByLabel('Group name').fill(club)
  await click(grower,'Create group')
  await tile(grower,club).click()
  const group= grower.url()
  await grower.getByLabel('Member email').fill('Buyer'+tag+'@example.com')
  await click(grower,'Invite member')
  await see(grower,'Buyer · invited')
  await market(grower)
  await listing(grower,produce)
  const ad=await tile(grower,produce).getAttribute('href')
  async function inaccessible(p) {
    const data=await market(p,ad.slice('#market'.length))
    assert(!data.items.some(i=>i.name===produce))
    assert.equal(await p.getByText('Contact · grower@example.com').count(),0)
  }
  await inaccessible(visitor)
  await inaccessible(buyer)
  console.log('PASS group ad hidden from outsider and pending invitee')
  await route(buyer,'community')
  await click(buyer,'Accept')
  await tile(buyer,club).waitFor()
  await market(buyer,'/produce')
  await tile(buyer,produce).click()
  await see(buyer,'Contact · grower@example.com')
  await buyer.locator('article img').evaluate(img=>img.decode())
  assert.equal(await button(buyer,'Delete').count(),0)
  await grower.goto(group)
  grower.once('dialog',d=>d.accept())
  await click(grower,'Remove')
  await grower.getByText('Buyer · contributor').waitFor({state:'detached'})
  await inaccessible(buyer)
  console.log('PASS member can see group produce and loses access after removal')
  await removeListing(grower,produce)
  await grower.goto(group)
  grower.once('dialog',d=>d.accept())
  await click(grower,'Delete group')
  await see(grower,'My communities')
  assert.deepEqual(errors,[])
  console.log('PASS cleanup and no browser exceptions')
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

