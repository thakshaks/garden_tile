// Run the following in PowerShell with the local Compose stack running:
// docker compose run -d --rm --no-deps --name gt-vision-e2e -e OPENAI_API_KEY=offline -e DOCTOR_MODEL=offline-fixture -v "./tests/doctor_fixture.py:/app/doctor_fixture.py:ro" plant-doctor python doctor_fixture.py
// docker compose run -d --rm --no-deps --name gt-core-e2e -e PLANT_DOCTOR_URL=http://gt-vision-e2e:8000 -p 127.0.0.1:18081:8000 core uvicorn config.asgi:application --host 0.0.0.0
// node tests/doctor-e2e.cjs
// docker stop gt-core-e2e gt-vision-e2e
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

// Stream multipart bodies unchanged. Keep the original browser Host and Origin.
async function localGateway(){
  const http=require('node:http')
  const proxy=http.createServer((req,res)=>{
    const doctor=req.url==='/api/core/doctor/'
    const out=http.request({hostname:'127.0.0.1',port:doctor?18081:8080,
      path:doctor?'/doctor/':req.url,method:req.method,headers:req.headers},up=>{
      res.writeHead(up.statusCode,up.headers)
      up.pipe(res)
    })
    out.on('error',()=>{res.statusCode=502;res.end()})
    req.on('aborted',()=>out.destroy())
    res.on('close',()=>out.destroy())
    req.pipe(out)
  })
  await new Promise(resolve=>proxy.listen(0,'127.0.0.1',resolve))
  return proxy
}

async function run(browser) {
  const p=await register(browser,'Reviewer')
  const guest=await register(browser,'Visitor')
  await route(p,'garden')
  await see(p,'explore suggestions')
  await click(p,'Add plant')
  await fill(p,{name:'Basil'})
  await click(p,'Add plant')
  await tile(p,'Basil').waitFor()
  const [{id}]=await plants(p)
  const endpoint=origin+'/api/core/doctor/'
  const doctor='garden/doctor/'+id
  const file=p.locator('input[name=photo]').first()
  const submit=button(p,'Analyse photo')
  const note=p.locator('[name=symptoms]')
  const consent=p.locator('[name=consent]')
  const save=p.locator('[name=save]')
  const upload=async()=>{
    await file.setInputFiles(photo(14))
    await p.getByAltText('Photo for assessment').evaluate(img=>img.decode())
  }
  async function analyse(code) {
    const waiting=p.waitForResponse(r=>r.url().endsWith('/api/core/doctor/') && r.request().method()==='POST')
    await submit.click()
    const result=await waiting
    assert.equal(result.status(),code,(await result.text()).slice(0,160))
    return result.json()
  }
  let proxy
  try {
    const ready=p.waitForResponse(r=>r.url()===endpoint)
    await route(p,doctor)
    const actual=await (await ready).json()
    assert.equal(typeof actual.configured,'boolean')
    await upload()
    if(!actual.configured){
      await p.getByText(/Vision analysis is not configured/).waitFor()
      assert(await submit.isDisabled())
      console.log('PASS live stack missing-key warning and upload disabled')
    }

    // Only the Doctor endpoint goes to disposable Core. Never call a live model.
    proxy = await localGateway()
    const status=p.waitForResponse(r=>r.url().endsWith('/api/core/doctor/'))
    await p.goto('http://127.0.0.1:'+proxy.address().port+'/login#'+doctor)
    const res=await status
    assert.equal(res.status(),200)
    const fixture=await res.json()
    assert.equal(fixture.model,'offline-fixture')
    assert(fixture.configured)
    assert(await submit.isDisabled())
    await file.setInputFiles({name:'large.jpg',mimeType:'image/jpeg',buffer:Buffer.alloc(5242881)})
    await see(p,'Choose a photo up to 5 MB.')
    assert(await submit.isDisabled())
    await upload()
    assert(!(await consent.isChecked()) && !(await save.isChecked()))
    await submit.click()
    assert(await consent.evaluate(el=>el.validity.valueMissing))
    await consent.check()
    await file.setInputFiles({name:'invalid.jpg',mimeType:'image/jpeg',buffer:Buffer.from('invalid')})
    await analyse(400)
    await p.getByText(/Check the date and upload/).waitFor()
    console.log('PASS preview, consent, oversize and corrupt upload checks')

    await upload()
    await save.check()
    for(const [symptom,code] of [['busy',429],['timeout',504]]){
      await note.fill(symptom)
      const result=await analyse(code)
      await see(p,result.error)
      assert.equal((await plants(p))[0].entries.length,0)
    }
    console.log('PASS provider rate limit and timeout without journal writes')
    await save.uncheck()
    await note.fill('unclear')
    const unclear=await analyse(200)
    assert.equal(unclear.saved,false)
    await see(p,'Another photo needed')
    await see(p,'Can you take a clearer photo?')
    for(const field of ['care','possible_causes','supplies']) assert.deepEqual(unclear.assessment[field],[])
    assert.equal((await plants(p))[0].entries.length,0)
    console.log('PASS unclear photo handling and journal opt-out')

    await p.setViewportSize({width:390,height:844})
    await upload()
    await note.fill('Test leaves')
    await consent.check()
    await save.check()
    const report=await analyse(200)
    assert(report.saved)
    await see(p,'Photo and report saved in your journal.')
    await see(p,'Possible issue')
    await see(p,'Check light levels.')
    await click(p,'Find nearby supplies · pot')
    await see(p,'No matches in your saved radius. Check Nearby and Marketplace.')
    await p.getByLabel('Follow-up date and time').fill('2030-04-02T10:00')
    await click(p,'Schedule follow-up')
    await see(p,'Follow-up scheduled in Care reminders.')
    await route(p,'garden/reminders/'+id)
    await see(p,'Check plant condition after Plant Doctor review')
    console.log('PASS mobile report, empty supply search and follow-up reminder')
    await route(p,'garden/journal/'+id)
    await p.reload()
    await see(p,'Plant Doctor · Test leaves')
    await p.getByText('View Plant Doctor report').click()
    await see(p,'Fixture observation')
    const [plant]=await plants(p)
    assert.equal(plant.entries.length,1)
    assert.deepEqual(plant.entries[0].assessment,report.assessment)
    const url=origin+await p.getByText('View photo').getAttribute('href')
    assert.equal((await p.request.get(url)).status(),200)
    assert.equal((await guest.request.get(url)).status(),404)
    assert.deepEqual(await plants(guest),[])
    assert.deepEqual(errors,[])
    console.log('PASS saved report and photo persistence, cross-account isolation')
  } finally {
    proxy?.close()
    proxy?.closeAllConnections()
    await route(p,'garden/reminders/'+id)
    p.once('dialog',d=>d.accept())
    await click(p,'Remove plant')
    await see(p,'explore suggestions')
    assert.deepEqual(await plants(p),[])
    console.log('PASS test plant cleanup')
  }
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

