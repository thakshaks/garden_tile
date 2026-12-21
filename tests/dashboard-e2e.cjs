// Run from the original repository root with Node, Playwright, Python and Compose.
const {chromium}=require('playwright')
const assert=require('node:assert/strict')
const {spawn}=require('node:child_process')
const {once}=require('node:events')
const server=spawn('python',['monitoring/dashboard.py'],{
  env:{...process.env,GARDEN_MONITOR_PORT:'18096'},stdio:['ignore','pipe','inherit']
})
async function check(){
  const url=(await once(server.stdout,'data'))[0].toString().trim().split(' ').pop()
  const browser=await chromium.launch({channel:process.env.E2E_CHANNEL||'msedge'})
  try {
    const page=await browser.newPage({viewport:{width:1440,height:960}})
    const errors=[]
    page.on('pageerror',e=>errors.push(e.message))
    const base=new URL(url).origin
    assert.equal((await page.request.get(base+'/metrics')).status(),403)
    await page.goto(url)
    await page.waitForFunction(()=>document.querySelectorAll('tbody tr').length===13,null,{timeout:120000})
    assert(!page.url().includes('#'))
    assert((await page.locator('#activity').innerText()).includes('PostgreSQL'))
    assert.doesNotMatch(await page.locator('#alerts').innerText(),/unavailable|Collection failed/)
    console.log('PASS access control, live metrics and all 13 services')
    for(const width of [1440,390]){
      await page.setViewportSize({width,height:900})
      assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
      console.log('PASS viewport',width)
    }
    const healthy=await page.locator('tbody .healthy').count()
    await page.selectOption('#filter','healthy')
    assert.equal(await page.locator('tbody .healthy').count(),healthy)
    assert.equal(await page.locator('tbody .running').count(),0)
    await page.click('#reload')
    await page.waitForFunction(()=>document.querySelectorAll('circle').length>=4,null,{timeout:100000})
    await page.click('#lock')
    await page.waitForSelector('#locked')
    assert.deepEqual(errors,[])
    console.log('PASS filter, refresh, sample history and lock')
  }finally{await browser.close()}
}
check().catch(e=>{console.error(e.message);process.exitCode=1}).finally(()=>server.kill())
