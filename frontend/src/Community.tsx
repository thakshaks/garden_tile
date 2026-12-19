import {cover,Empty} from './Shell'
import {useEffect, useState, type FormEvent} from 'react'

type Item = {id:number, name:string}
type Member = Item & {role:string, creator:boolean}
type Group = Item & {role:string, members:Member[]}
type Organisation = Item & {count:number, following:boolean}
type Overview = {groups:Group[], invites:Item[], organisations:Organisation[], followers?:number}

export default function Community({profile,csrf,view,target}:{view:string,target:number,profile:number, csrf:string}) {
  const [data,setData] = useState<Overview>()
  const [error,setError] = useState('')
  const [busy,setBusy] = useState(false)
  const [message,setMessage] = useState('')
  async function update(action='', group=0, target=0, fields:Record<string,string>={}) {
    setBusy(true)
    setError('')
    setMessage('')
    try {
      const res = await fetch('/api/core/community/', action ? {
        method:'POST', headers:{'X-CSRFToken':csrf},
        body:new URLSearchParams({...fields,action,profile:String(profile),group:String(group),target:String(target)})
      } : {})
      const body = await res.json()
      if (!res.ok) {
        setError(body.error)
        return false
      }
      setData(body)
      if (action==='invite') setMessage('Invitation added to their Community inbox.')
      return true
    } catch {
      setError('Could not refresh communities. Reload the page to try again.')
      return false
    } finally { setBusy(false) }
  }
  useEffect(()=>{void update()},[])
  function submit(action:string, group=0) {
    return async (e:FormEvent<HTMLFormElement>)=>{
      e.preventDefault()
      const form=e.currentTarget
      if(await update(action,group,0,Object.fromEntries(new FormData(form)) as Record<string,string>)){
        form.reset()
        if(action==='create'){create(false);location.hash='community'}
      }
    }
  }
  const [creating,create]=useState(false)
  const group=data?.groups?.find(g=>g.id===target)
  return <fieldset disabled={busy} className="space-y-5">
    <div className="title"><h1>{group?.name||(view==='invites'?'Invitations':view==='orgs'?'Organisations':'My communities')}</h1>
      {data?.followers===undefined&&<button onClick={()=>create(!creating)}>{creating?'Cancel':'Create group'}</button>}</div>
    {creating&&<form onSubmit={submit('create')}><label>Group name<input required name="name" maxLength={80}/></label><button>Create group</button></form>}
    {error && <p role="alert" className="text-red-800">{error}</p>}
    {message && <p role="status">{message}</p>}
    {data && (data.followers !== undefined ? <p>Followers · {data.followers}</p> : <>
      {view==='invites'&&!data.invites.length&&<p>No open invitations.</p>}
      {data.invites.length>0 && <h3 className="font-semibold">Invitations</h3>}
      {data.invites.map(i=><div key={i.id} className="flex flex-wrap gap-3">
        <strong>{i.name}</strong>
        <button className="link" onClick={()=>update('accept',i.id)}>Accept</button>
        <button className="link" onClick={()=>update('decline',i.id)}>Decline</button>
      </div>)}
      {!view&&!data.groups.length&&<Empty pic={25}>Create a group or accept an invitation to get started.</Empty>}
      {!view&&<div className="tiles">{data.groups.map((g,i)=>
        <a className="tile" key={g.id} href={'#community/group/'+g.id}>
          <span className="media"><img src={cover([25,2,4,18,26,22][i%6])} alt=""/></span>
          <span className="caption"><strong>{g.name}</strong><small>{g.members.length} members · {g.role}</small></span></a>)}</div>}
      {data.groups.filter(g=>g.id===target).map(g=><section key={g.id} className="single bg-white p-5 rounded-xl space-y-4">
        <a className="link" href={'#feed/group:'+g.id}>View group posts →</a>
        {g.members.map(m=><div className="flex flex-wrap gap-3 border-b border-emerald-100 py-3" key={m.id}>
          <span>{m.name} · {m.creator?'founder':m.role}</span>
          {g.role==='admin' && !m.creator && m.id!==profile && <>
            {m.role!=='invited' && <button className="link" onClick={()=>update(m.role==='admin'?'contributor':'admin',g.id,m.id)}>
              {m.role==='admin'?'Make contributor':'Make admin'}</button>}
            <button className="link" onClick={()=>confirm('Remove '+m.name+' from '+g.name+'?') && update('remove',g.id,m.id)}>
              {m.role==='invited'?'Cancel invite':'Remove'}</button>
          </>}
        </div>)}
        {g.role==='admin' && <form onSubmit={submit('invite',g.id)}>
          <label>Member email<input type="email" required name="email"/></label><button>Invite member</button>
        </form>}
        {!g.members.some(m=>m.creator && m.id===profile) &&
          <button className="link mr-4" onClick={()=>confirm('Leave '+g.name+'?') && update('leave',g.id)}>Leave group</button>}
        {g.role==='admin' && <button className="link" onClick={()=>confirm('Permanently delete '+g.name+' for everyone?') && update('delete',g.id)}>Delete group</button>}
      </section>)}
      {(!view||view==='orgs')&&<>
      <h3 className="font-semibold">Organisations</h3>
      {!data.organisations.length && <p>No organisations yet.</p>}
      {data.organisations.map(o=><div key={o.id} className="flex justify-between flex-wrap gap-2">
        <span>{o.name} · {o.count} followers</span>
        <button className="link" onClick={()=>update(o.following?'unfollow':'follow',0,o.id)}>{o.following?'Unfollow':'Follow'}</button>
      </div>)}
      </>}
    </>)}
  </fieldset>
}
