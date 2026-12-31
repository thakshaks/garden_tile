// Read-only checks for a newly populated local demo. Run after python demo.py.
const {chromium} = require('playwright')
const assert = require('node:assert/strict')
const origin = 'http://127.0.0.1:8081'

async function check(browser, alias, portal, mobile) {
  const p = await browser.newPage(mobile ? {
    viewport: {width: 390, height: 844}, isMobile: true, hasTouch: true
  } : {viewport: {width: 1440, height: 900}})
  p.setDefaultTimeout(60000)
  const read = async route => {
    const response = await p.request.get(origin + '/api/core/' + route + '/')
    assert.equal(response.status(), 200, route)
    return response.json()
  }
  const see = async text => p.getByText(text, {exact:true}).first().waitFor()
  const visit = async section => p.goto(origin + '/login#' + section)
  await p.goto(origin + portal + '/login')
  await p.locator('[name=email]').fill(alias + '@example.com')
  await p.locator('[name=password]').fill('Balcony!2026')
  await p.getByRole('button', {name:'Sign in', exact:true}).click()
  await p.locator('.avatar').waitFor()
  if (alias === 'demo') {
    await see('A shelf full of seedlings')
    const {posts} = await read('posts')
    assert.equal(posts.length, 20)
    assert(posts.some(post => post.title === 'Roses after the rain'))
    assert.equal((await read('community')).groups.length, 6)
    const {plants} = await read('garden')
    assert.equal(plants.length, 3)
    assert(plants.every(x => x.entries.length === 3 && x.reminders.length && x.entries.some(e => e.photo)))
    assert((await read('location')).trends.includes('cherry tomato'))
    const {stores,items} = await read('market')
    assert.equal(stores.filter(s => s.kind === 'nursery').length, 4)
    assert(stores.every(s => s.km !== null))
    assert.equal(items.length, 20)
    assert.equal(items.filter(i => !i.seller).length, 6)
    assert(items.every(i => i.photo && i.available))
    await visit('garden')
    await see('Cherry tomato')
    await visit('community')
    await see('Pune Balcony Gardeners')
    await see('Kitchen Herb Circle')
    await visit('market')
    await see('Fern Lane Nursery')
    await visit('events')
    await see('Grow herbs in small spaces')
    const {events} = await read('events')
    assert.equal(events.filter(e => e.public).length, 2)
    assert.equal(events.filter(e => !e.public).length, 2)
  } else if (alias === 'isha') {
    const {groups} = await read('community')
    assert.equal(groups.find(g => g.name === 'Kitchen Herb Circle').role, 'admin')
    assert(!(await read('posts')).posts.some(post => post.title === 'First harvest'))
    const {items} = await read('market')
    assert(items.some(item => item.name === 'Fresh mint bunch' && item.own))
    assert(!items.some(item => item.name === 'Cherry tomatoes'))
  } else if (alias === 'roots') {
    const {items} = await read('market')
    assert.deepEqual(items.filter(i => i.own).map(i => i.name).sort(),
      ['Balcony tomato kit', 'Spearmint duo', 'Sweet basil pot'])
  } else if (alias === 'nursery') {
    assert.equal((await read('market')).items.filter(i => i.own).length, 3)
  } else {
    const workshop = (await read('events')).events.find(e => e.category === 'Workshop')
    assert(workshop.own && workshop.count === 3)
  }
  await p.close()
  console.log('PASS', alias, mobile ? 'mobile' : 'desktop')
}

async function run() {
  const browser = await chromium.launch({channel: process.env.E2E_CHANNEL || 'msedge'})
  try {
    await check(browser, 'demo', '', false)
    await check(browser, 'demo', '', true)
    await check(browser, 'isha', '', true)
    await check(browser, 'roots', '/business', false)
    await check(browser, 'nursery', '/business', false)
    await check(browser, 'events', '/organisation', false)
  } finally { await browser.close() }
}
run().catch(error => {console.error(error); process.exitCode = 1})
