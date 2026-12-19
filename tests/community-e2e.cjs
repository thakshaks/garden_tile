// Run against the local Compose stack with Node and Playwright:
// node tests/community-e2e.cjs. Creates three disposable local accounts.
const { chromium } = require('playwright')
const { randomUUID } = require('node:crypto')
const assert = require('node:assert/strict')
const origin = 'http://127.0.0.1:8080'
const tag = randomUUID().slice(0, 10)
const club = 'Basil club ' + tag
const title = 'Private garden ' + tag
const button = (p, name) => p.getByRole('button', {name, exact:true})
const see = (p, text) => p.getByText(text, {exact:true}).first().waitFor()
const route = (p, hash) => p.goto(origin + '/login#' + hash)
const errors = []

async function register(browser, role) {
  const p = await browser.newPage()
  p.setDefaultTimeout(45000)
  p.on('pageerror', e => errors.push(e.message))
  await p.goto(origin + '/login')
  await button(p, 'Create account').click()
  await p.getByLabel('Display name').fill(role)
  await p.getByLabel('Email address').fill(role + tag + '@example.com')
  await p.getByLabel('Password').fill(randomUUID() + 'Aa1!')
  await button(p, 'Create account').click()
  await p.locator('.avatar').waitFor()
  return p
}

async function denied(p, link) {
  const response = p.waitForResponse(r => r.url().includes('/api/core/posts/?tab=link'))
  await p.goto(link)
  const result = await response
  assert.equal(result.status(), 200)
  assert.deepEqual((await result.json()).posts, [])
  await see(p, 'Post unavailable for this profile.')
  assert.equal(await p.getByText(title).count(), 0)
}

async function run(browser) {
  const [owner, member, outsider] = await Promise.all(
    ['Founder','Member','Visitor'].map(role => register(browser, role)))
  await route(owner, 'community')
  await button(owner, 'Create group').click()
  await owner.getByLabel('Group name').fill(club)
  await button(owner, 'Create group').click()
  await owner.getByText(club, {exact:true}).click()
  const groupUrl = owner.url()
  await owner.getByLabel('Member email').fill('Member' + tag + '@example.com')
  await button(owner, 'Invite member').click()
  await see(owner, 'Member · invited')
  console.log('PASS founder created a group and invited a member')

  await route(owner, 'feed')
  await button(owner, 'New post').click()
  await owner.locator('select[name=kind]').selectOption({label:'Blog'})
  await owner.locator('[name=title]').fill(title)
  await owner.locator('[name=body]').fill('My basil has sprouted.')
  await owner.locator('select[name=audience]').selectOption('groups')
  await owner.getByLabel(club).check()
  const mine = owner.waitForResponse(r => r.url().includes('/api/core/posts/?tab=mine'))
  await button(owner, 'Publish').click()
  await see(owner, title)
  const post = (await (await mine).json()).posts.find(row => row.title === title)
  assert.equal(post.public, false)
  const link = origin + '/?post=' + post.id
  await Promise.all([denied(outsider, link), denied(member, link)])
  const overview = outsider.waitForResponse(r => r.url().endsWith('/api/core/community/'))
  await outsider.goto(groupUrl)
  assert.deepEqual((await (await overview).json()).groups, [])
  await see(outsider, 'My communities')
  assert.equal(await button(outsider, 'Invite member').count(), 0)
  assert.equal(await outsider.getByText(club).count(), 0)
  console.log('PASS outsider and pending invitee cannot open private post or see its contents')

  await route(member, 'community')
  await button(member, 'Accept').click()
  await member.locator('a.tile').filter({hasText:club}).click()
  await see(member, 'Member · contributor')
  for (const label of ['Invite member','Delete group','Remove','Make admin'])
    assert.equal(await button(member, label).count(), 0)
  await member.getByText('View group posts', {exact:false}).click()
  await see(member, title)
  assert.equal(await button(member, 'Edit').count(), 0)
  await member.goto(link)
  await see(member, title)
  await button(member, 'Save').click()
  await member.locator('article').getByText('Saved').waitFor()
  await route(member, 'profile/saved')
  await see(member, title)
  console.log('PASS accepted contributor can read and bookmark, without admin controls')

  await owner.goto(groupUrl)
  await button(owner, 'Make admin').click()
  await see(owner, 'Member · admin')
  await member.goto(groupUrl)
  await button(member, 'Invite member').waitFor()
  await button(owner, 'Make contributor').click()
  await see(owner, 'Member · contributor')
  await member.reload()
  await see(member, 'Member · contributor')
  assert.equal(await button(member, 'Invite member').count(), 0)
  console.log('PASS promotion and demotion change permissions on refresh')

  owner.once('dialog', d => d.accept())
  await button(owner, 'Remove').click()
  await owner.getByText('Member · contributor').waitFor({state:'detached'})
  await denied(member, link)
  await route(member, 'profile/saved')
  await see(member, 'No posts here yet.')
  assert.equal(await member.getByText(title).count(), 0)
  console.log('PASS removed member loses link and saved post access')
  owner.once('dialog', d => d.accept())
  await button(owner, 'Delete group').click()
  await see(owner, 'My communities')
  assert.deepEqual(errors, [])
  console.log('PASS founder deleted test group')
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

