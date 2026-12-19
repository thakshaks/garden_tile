import { useEffect, useState, type FormEvent } from 'react'
import Community from './Community'
import Posts from './Posts'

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

  return <fieldset disabled={busy} className="account space-y-5">
    {message && <p role="alert" className="text-red-800">{message}</p>}
    {!session ? busy && 'Loading…' : !session.email ? <>
      <nav className="flex flex-wrap gap-3">
        {Object.entries(portals).map(([name,url]) =>
          <a key={name} href={url} className={'capitalize '+(name===kind?'font-bold underline underline-offset-8':'')}>{name}</a>)}
      </nav>
      <form onSubmit={submit(register?'register':'login')}>
        <h2>{register?'Create a '+kind+' account':'Sign in'}</h2>
        {register && <label>Display name<input required name="name" maxLength={80}/></label>}
        <label>Email<input required type="email" name="email" autoComplete="username"/></label>
        <label>Password<input required type="password" name="password" autoComplete={register?'new-password':'current-password'}/></label>
        <button>{register?'Register':'Sign in'}</button>
      </form>
      <button className="link" onClick={()=>setRegister(!register)}>{register?'Already registered? Sign in':'Create an account'}</button>
    </> : <>
      <p>{session.email} · <button className="link" onClick={()=>call('logout',{})}>Sign out</button></p>
      <h2>{active?.name || 'Choose a profile'}</h2>
      {active && active.kind !== 'business' &&
        <div key={active.id} className="space-y-6">
          <Posts profile={active.id} personal={active.kind==='personal'} csrf={session.csrf}/>
          <Community profile={active.id} csrf={session.csrf}/>
        </div>}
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
    </>}
  </fieldset>
}
