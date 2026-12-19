// Run with Node and Playwright installed: node tests/e2e.cjs
// Local development only. Creates a unique account and private fixtures per run.
const { chromium } = require('playwright')
const { randomUUID } = require('node:crypto')
const assert = require('node:assert/strict')
const email = 'garden-' + randomUUID().slice(0,12) + '@example.com'
const password = randomUUID() + 'Aa1!'
const url = 'http://127.0.0.1:8080/login'

async function run(browser) {
  const errors = []
  async function open(mobile) {
    const page = await browser.newPage({
      viewport: mobile ? {width:390,height:844} : {width:1440,height:900},
      isMobile:mobile, hasTouch:mobile
    })
    page.setDefaultTimeout(30000)
    page.on('pageerror', e => errors.push(e.message))
    page.on('response', r => {
      if (r.status() >= 400 && r.url().includes('/api/'))
        errors.push(r.status() + ' ' + new URL(r.url()).pathname)
    })
    await page.goto(url)
    return page
  }
  let p = await open(false)
  const button = name => p.getByRole('button',{name,exact:true}).click()
  const fill = (name,value) => p.locator('[name="'+name+'"]:visible').fill(value)
  const credentials = async () => {
    await fill('email',email)
    await fill('password',password)
  }
  const fits = async () => assert(await p.evaluate(() =>
    document.documentElement.scrollWidth <= innerWidth), 'Horizontal overflow at '+p.url())
  try {
    await button('Create account')
    await fill('name','Garden Tester')
    await credentials()
    await button('Create account')
    await p.locator('.avatar').waitFor()
    console.log('PASS registration')
    const navigate = section => p.locator('a[href="#'+section+'"]:visible').first().click()
    const visible = text => p.getByText(text,{exact:true}).first().waitFor()
    await navigate('garden')
    await button('Add plant')
    await fill('name','Test basil')
    await button('Add plant')
    await visible('Test basil')
    await p.reload()
    await visible('Test basil')
    await fits()
    console.log('PASS plant persistence')
    await navigate('community')
    await button('Create group')
    await fill('name','Basil club')
    await button('Create group')
    await visible('Basil club')
    console.log('PASS create group')
    await navigate('feed')
    await button('New post')
    await p.locator('select[name=kind]').selectOption({label:'Blog'})
    await fill('title','Growing basil')
    await fill('body','My basil has two new leaves today.')
    await p.locator('select[name=audience]').selectOption('groups')
    await p.getByLabel('Basil club').check()
    await button('Publish')
    await visible('Growing basil')
    await button('Save')
    await visible('Saved')
    console.log('PASS group blog and bookmark')
    await navigate('profile')
    await button('Sign out')
    await visible('Personal sign-in')
    await p.close()
    p = await open(true)
    await credentials()
    await button('Sign in')
    await visible('Growing basil')
    await visible('Saved')
    await fits()
    console.log('PASS mobile login and saved post persistence')
    for (const [section,title] of [['market','Local market'],['events','Events'],['garden','My Garden']]) {
      await navigate(section)
      await p.getByRole('heading',{name:title,exact:true}).first().waitFor()
      await fits()
      console.log('PASS mobile', section)
    }
    await button('Section menu')
    await navigate('garden/journal')
    await p.getByText('Test basil',{exact:true}).first().click()
    await p.getByText('+ Record care or growth').click()
    await fill('note','Two new leaves')
    await button('Save entry')
    await visible('Two new leaves')
    await fits()
    console.log('PASS mobile journal')
    assert.deepEqual(errors,[])
  } catch (error) {
    console.error(await p.locator('input:invalid').evaluateAll(all=>all.map(el=>el.validationMessage)),errors, await p.locator('body').innerText().catch(()=>''), error.message)
    process.exitCode = 1
  }
}

chromium.launch({channel:process.env.E2E_CHANNEL || 'msedge'}).then(async browser => {
  try { await run(browser) } finally { await browser.close() }
})

