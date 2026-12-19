import { useEffect, useState, type FormEvent } from 'react'
import Shell,{Brand} from './Shell'
import {ChevronRight} from 'lucide-react'
type Profile = {id:number, kind:string, name:string, role:string}
type Session = {csrf:string, email?:string, profiles:Profile[], active:number|null, staff?:string[]}
const portals = {personal:'/login', business:'/business/login', organisation:'/organisation/login'}
const kind = Object.keys(portals).find(k => location.pathname.startsWith('/'+k+'/')) || 'personal'

export default function Account() {
  const [session, setSession] = useState<Session>()
  const [register, setRegister] = useState(false)
  const [message, setMessage] = useState('')
  const [busy, setBusy] = useState(false)
  const active = session?.profiles.find(p => p.id === session.active)

  async function call(action:string, fields?:Record<string,string>) {
    setMessage('')
    setBusy(true)
    try {
      const response = await fetch('/api/core/auth/'+action+'/', fields ? {
        method:'POST', headers:{'X-CSRFToken':session?.csrf || ''},
        body:new URLSearchParams(fields)
      } : {})
      const result = await response.json()
      if (!response.ok) setMessage(result.error)
      else {
        if(['switch','logout','create'].includes(action)) {
          history.replaceState(null,'',location.pathname)
        }
        setSession(result)
        setRegister(false)
      }
    } catch {
      setMessage('Could not reach your account. Refresh and try again.')
    } finally { setBusy(false) }
  }

  useEffect(() => { void call('session') }, [])
  function submit(action:string) {
    return (event:FormEvent<HTMLFormElement>) => {
      event.preventDefault()
      const fields = Object.fromEntries(new FormData(event.currentTarget)) as Record<string,string>
      void call(action, {kind, id:String(active?.id), ...fields})
    }
  }

  const alert=message&&<p className="warning" role="alert">{message}</p>
  if(!session)return <div className="loading"><Brand/>{alert||'Loading…'}</div>
  if(!session.email)return <main className="signin">
    <section className="hero"><small>The Garden Tile community</small><h2>Grow with your neighbours</h2></section>
    <section className="access"><fieldset disabled={busy}>
      <Brand/>
      <h1>{register?'Create '+(kind==='organisation'?'an ':'a ')+kind+' account':kind[0].toUpperCase()+kind.slice(1)+' sign-in'}</h1>
      {alert}
      <form onSubmit={submit(register?'register':'login')}>
        {register&&<label>Display name<input required name="name" maxLength={80} autoComplete="name"/></label>}
        <label>Email address<input required type="email" name="email" autoComplete="username" placeholder="you@example.com"/></label>
        <label>Password<input required type="password" name="password" placeholder="Enter your password" autoComplete={register?'new-password':'current-password'}/></label>
        <button>{register?'Create account':'Sign in'}</button>
      </form>
      <button className="row" onClick={()=>{setRegister(!register);setMessage('')}}>{register?'Already registered? Sign in':'Create account'}<ChevronRight/></button>
      {Object.entries(portals).filter(([k])=>k!==kind).map(([k,url])=>
        <a key={k} href={url+location.search} className="row">{k[0].toUpperCase()+k.slice(1)} sign-in<ChevronRight/></a>)}
    </fieldset></section>
  </main>
  const settings=<fieldset disabled={busy} className="settings space-y-5">
      <h1>My profile</h1>
      {alert}
      <p>{session.email} · <button className="link" onClick={()=>call('logout',{})}>Sign out</button></p>
      <h3 className="font-semibold">Your profiles</h3>
      {session.profiles.map(p=><button key={p.id} disabled={p.id===active?.id}
        className="block w-full text-left" onClick={()=>call('switch',{id:String(p.id)})}>
        {p.name} · {p.kind} · {p.role} {p.id===active?.id?'✓':''}</button>)}
      {active?.role==='owner' && <form key={active.id} onSubmit={submit('rename')}>
        <label>Display name<input name="name" defaultValue={active.name} required maxLength={80}/></label><button>Rename</button>
      </form>}
      {session.staff && <details><summary>Manage staff</summary>
        <form onSubmit={submit('grant')}>
          <label>Registered email<input type="email" name="email" required/></label><button>Grant staff access</button>
        </form>
        {session.staff.map(email=><p key={email}>{email} <button className="link" onClick={()=>call('revoke',{email,id:String(active?.id)})}>Remove</button></p>)}
      </details>}
      <details><summary>Add a profile</summary>
        <form onSubmit={submit('create')}>
          <label>Account type<select name="kind">{Object.keys(portals).map(k=><option key={k}>{k}</option>)}</select></label>
          <label>Display name<input name="name" required maxLength={80}/></label><button>Create profile</button>
        </form>
      </details>
  </fieldset>
  return active?<Shell key={active.id} profile={active} csrf={session.csrf}>{settings}</Shell>:settings
}
