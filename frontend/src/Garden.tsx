import {cover,Empty} from './Shell'
import {useEffect,useState,useRef,type FormEvent} from 'react'
import Recommendations from './Recommendations'
import Doctor,{Report,type Assessment} from './Doctor'

type Entry={id:number,day:string,note:string,photo:boolean,assessment?:Assessment}
type Care={id:number,task:string,due:string,interval:number,notified:boolean}
type Plant={id:number,name:string,variety:string,location:string,planted:string|null,
  entries:Entry[],reminders:Care[]}
const api='/api/core/garden/'
function local(date=new Date()){
  return new Date(date.getTime()-date.getTimezoneOffset()*60000).toISOString().slice(0,16)
}
const today=()=>local().slice(0,10)
const photo=(entry:Entry)=>api+entry.id+'/photo/'

export default function Garden({profile,csrf,view,target}:{view:string,target:number,profile:number,csrf:string}){
  const [plants,setPlants]=useState<Plant[]>([])
  const [selected,select]=useState(target)
  const [error,setError]=useState('')
  const [busy,setBusy]=useState(false)
  const seq=useRef(0)
  const [adding,add]=useState(false)
  const plant=plants.find(p=>p.id===selected)
  const alerts=plants.flatMap(p=>p.reminders.filter(r=>r.notified).map(r=>({p,r})))

  async function request(action='',fields=new FormData()){
    const version=++seq.current
    if(action){setBusy(true);setError('')}
    fields.set('action',action)
    fields.set('profile',String(profile))
    fields.set('plant',String(selected))
    if(fields.get('due') && action!=='done')
      fields.set('due',new Date(String(fields.get('due'))).toISOString())
    try{
      const response=await fetch(api,action?{method:'POST',body:fields,headers:{'X-CSRFToken':csrf}}:{})
      const result=await response.json()
      if(version!==seq.current)return false
      if(!response.ok){
        if(response.status===401||response.status===403)setPlants([])
        setError(result.error)
        return false
      }
      if(action==='add'){
        const id=result.plants.find((p:Plant)=>!plants.some(old=>old.id===p.id))?.id||0
        select(id);add(false)
        if(view==='suggest')location.hash='garden/journal/'+id
      }
      if(action==='remove')select(0)
      setPlants(result.plants)
      return true
    }catch{
      setError('Could not refresh your garden. Check your connection or photo size.')
      return false
    }finally{if(action)setBusy(false)}
  }
  useEffect(()=>{
    if(busy)return
    void request()
    const timer=setInterval(()=>void request(),30000)
    return ()=>clearInterval(timer)
  },[busy])
  function submit(action:string){
    return async(e:FormEvent<HTMLFormElement>)=>{
      e.preventDefault()
      const form=e.currentTarget
      const fields=new FormData(form)
      const file=fields.get('photo') as File|null
      if(file && file.size>5*1024**2){setError('Choose a photo up to 5 MB.');return}
      if(await request(action,fields)){
        form.reset()
        form.closest('details')?.removeAttribute('open')
      }
    }
  }
  function change(action:string,id:number,due=''){
    if(action!=='done'&&!confirm('Permanently remove this '+(action==='remove'?'plant and all its records':action==='erase'?'journal entry':'reminder')+'?'))return
    const fields=new FormData()
    fields.set('id',String(id))
    fields.set('day',today())
    fields.set('due',due)
    void request(action,fields)
  }
  function plantForm(p?:Plant){
    return <details open={!p} className={p?"":"expanded"} key={p?JSON.stringify([p.name,p.variety,p.location,p.planted]):'add'}>
      <summary>{p?'Edit plant':'+ Add plant'}</summary>
      <form onSubmit={submit(p?'edit':'add')}>
        <label>Plant name<input required name="name" maxLength={80} defaultValue={p?.name}/></label>
        <label>Species or variety<input name="variety" maxLength={100} defaultValue={p?.variety}/></label>
        <label>Growing spot<input name="location" maxLength={100} placeholder="Kitchen window" defaultValue={p?.location}/></label>
        <label>Planted on<input type="date" name="planted" defaultValue={p?.planted||''}/></label>
        <button>{p?'Save changes':'Add plant'}</button>
      </form>
    </details>
  }
  function schedule(r?:Care){
    return <details key={r?.due||'schedule'}>
      <summary>{r?'Change reminder':'+ Set reminder'}</summary>
      <form onSubmit={submit(r?'reschedule':'schedule')}>
        <input type="hidden" name="id" value={r?.id||''}/>
        <label>Care task<input required name="task" placeholder="Water the basil" maxLength={120} defaultValue={r?.task}/></label>
        <label>Due in local time<input required type="datetime-local" name="due" defaultValue={r?local(new Date(r.due)):local(new Date(Date.now()+3600000))}/></label>
        <label>Repeat every (days, 0 for once)<input type="number" name="interval" required min="0" max="365" defaultValue={r?.interval||0}/></label>
        <button>Save reminder</button>
      </form>
    </details>
  }
  const heading=({journal:'Journal',gallery:'Growth gallery',reminders:'Care reminders',doctor:'Plant Doctor',suggest:'Plant suggestions'} as Record<string,string>)[view]||'My Garden'
  return <fieldset disabled={busy} className="min-w-0 space-y-5">
    <div className="title"><h1>{heading}</h1><button onClick={()=>add(!adding)}>{adding?'Cancel':'Add plant'}</button></div>
    {adding&&plantForm()}
    {alerts.length>0 && <aside aria-live="polite" className="mb-4 rounded-xl bg-amber-50 p-3">
      <strong>Care due · {alerts.length}</strong>
      {alerts.map(({p,r})=><button key={r.id} className="link block text-left" onClick={()=>{
        location.hash='garden/reminders/'+p.id
      }}>{p.name} · {r.task}</button>)}
    </aside>}
    {error&&<p role="alert" className="text-red-800">{error}</p>}
    {view==='suggest'?<div className="single">      <Recommendations profile={profile} csrf={csrf} names={plants.map(p=>p.name.trim().toLowerCase())}
        add={(name,space)=>{
          const fields=new FormData()
          fields.set('name',name)
          fields.set('location',space)
          return request('add',fields)
        }}/>
    </div>:<>
      {!busy&&!plants.length&&<Empty pic={27}>Add your first plant or <a href="#garden/suggest">explore suggestions</a>.</Empty>}
      {view&&!plant&&plants.length>0&&<p>Select a plant to continue.</p>}
      {(!plant||!view)&&<div className="tiles">{plants.map((p,i)=>{
        const latest=p.entries.find(e=>e.photo)
        const art=({basil:27,mint:28,tomato:24,aloe:6,rose:15,flowers:7} as Record<string,number>)[p.name.toLowerCase()]||[11,14,6,7][i%4]
        return <a className="tile" key={p.id} href={'#garden/'+(view||'journal')+'/'+p.id}>
          <span className="media"><img src={latest?photo(latest):cover(art)} alt=""/></span>
          <span className="caption"><strong>{p.name}</strong><small>{p.reminders.find(r=>r.notified)?.task||p.location||p.variety||p.entries.length+' entries'}</small></span>
        </a>
      })}</div>}
      {plant&&<section key={plant.id} className="single space-y-4">
        <button className="link" onClick={()=>{select(0);if(target)location.hash='garden/'+view}}>← Choose another plant</button>
        <h2>{plant.name}</h2>
        <p>{[plant.variety,plant.location,plant.planted&&'Planted '+plant.planted].filter(Boolean).join(' · ')}</p>
        {plantForm(plant)}
        {view==='doctor'&&<Doctor profile={profile} csrf={csrf} plant={plant.id} name={plant.name}
          refresh={()=>void request()} remind={fields=>request('schedule',fields)}/>}
        {(!view||view==='reminders')&&<><h3 className="font-bold">Care reminders</h3>
        {plant.reminders.map(r=><article key={r.id} className="bg-white rounded-xl p-4 space-y-2">
          <b>{r.notified?'Due · ':''}{r.task}</b>
          <p>{new Date(r.due).toLocaleString()} · {r.interval?'Every '+r.interval+' day(s)':'Once'}</p>
          <button onClick={()=>change('done',r.id,r.due)}>Mark done</button>
          {schedule(r)}
          <button className="link" onClick={()=>change('cancel',r.id)}>Cancel reminder</button>
        </article>)}
        {schedule()}</>}
        {(!view||view==='gallery')&&<><h3 className="font-bold">Growth gallery</h3>
        <div className="flex overflow-x-auto gap-3">
          {plant.entries.filter(e=>e.photo).reverse().map(e=><figure key={e.id} className="shrink-0">
            <a href={photo(e)} target="_blank" rel="noreferrer"><img src={photo(e)} alt={e.note||plant.name} className="rounded-lg size-36 object-cover"/></a>
            <figcaption>{e.day}</figcaption>
          </figure>)}
          {!plant.entries.some(e=>e.photo)&&'Add a journal photo to start tracking growth.'}
        </div>
        </>}
        {(!view||view==='journal'||view==='gallery'||view==='doctor')&&<>
        <h3 className="font-bold">Journal</h3>
        <details><summary>+ Record care or growth</summary>
          <form onSubmit={submit('entry')}>
            <label>Date<input type="date" name="day" required defaultValue={today()}/></label>
            <label>Note<textarea className="block border p-2 rounded w-full" name="note" maxLength={5000}/></label>
            <label>Photo · up to 5 MB<input type="file" name="photo" accept="image/png,image/jpeg,image/webp"/></label>
            <button>Save entry</button>
          </form>
        </details>
        {plant.entries.map(e=><article key={e.id} className="bg-white rounded-xl p-4">
          <small>{e.day}</small><p className="whitespace-pre-wrap">{e.note}</p>
          {e.assessment&&<details><summary>View Plant Doctor report</summary><Report report={e.assessment}/></details>}
          {e.photo&&<a className="underline mr-3" href={photo(e)} target="_blank" rel="noreferrer">View photo</a>}
          <button className="link" onClick={()=>change('erase',e.id)}>Delete entry</button>
        </article>)}
        </>}
        <button className="link" onClick={()=>change('remove',plant.id)}>Remove plant</button>
      </section>}
    </>}
  </fieldset>
}
