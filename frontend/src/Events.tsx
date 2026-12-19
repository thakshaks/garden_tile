import {cover,Empty} from './Shell'
import {useEffect,useRef,useState,type FormEvent} from 'react'

type Occasion={id:number,title:string,venue:string,start:string,end:string,details:string,
  category:string,theme:string,organiser:string,public:boolean,own:boolean,groups:string[],
  guests:string[],count:number,attending:boolean,lat:number|null,lon:number|null,km:number|null}
type Calendar={events:Occasion[],groups:Record<string,string>,locationError?:boolean}
const api='/api/core/events/'
const local=(iso:string)=>{
  const d=new Date(iso)
  return new Date(d.getTime()-d.getTimezoneOffset()*60000).toISOString().slice(0,16)
}
const when=(iso:string)=>new Date(iso).toLocaleString(undefined,{dateStyle:'medium',timeStyle:'short'})

function Poster({event:e}:{event:Occasion}){
  const ref=useRef<HTMLCanvasElement>(null)
  useEffect(()=>{
    const ctx=ref.current!.getContext('2d')!
    const leaf=e.theme==='Leaf'
    ctx.fillStyle=leaf?'#104737':'#7b321d'
    ctx.fillRect(0,0,900,1080)
    ctx.fillStyle=leaf?'#b6d790':'#ffc57a'
    for(let i=0;i<9;i++){
      ctx.beginPath()
      ctx.ellipse(90+i*90,142,29,68,i%2?0.64:-0.64,0,Math.PI*2)
      ctx.fill()
    }
    ctx.textAlign='center'
    function line(text:string,y:number,size:number,serif=false){
      ctx.font=serif?'bold '+size+'px Georgia':size+'px sans-serif'
      ctx.fillText(text,450,y,780)
    }
    function wrap(text:string,y:number,limit:number,size:number,serif=false){
      const chars=Array.from(text)
      while(chars.length){
        let n=limit
        const gap=chars.slice(0,n).lastIndexOf(' ')
        if(chars.length>n&&gap>n*0.65)n=gap+1
        line(chars.splice(0,n).join('').trim(),y,size,serif)
        y+=size+9
      }
    }
    line('GARDEN TILE   /   '+e.category.toUpperCase(),275,32)
    ctx.fillStyle='#fffaed'
    wrap(e.title,370,30,58,true)
    line(when(e.start),675,43,true)
    line('Until '+when(e.end),730,30)
    wrap(e.venue,800,48,30)
    line('Hosted by '+e.organiser,1005,29)
  },[e])
  return <>
    <canvas ref={ref} width="900" height="1080" className="rounded-xl w-full max-w-sm mx-auto"
      aria-label={e.title+' at '+e.venue+' on '+when(e.start)}/>
    {e.public&&<button className="link" onClick={()=>{
      const a=document.createElement('a')
      a.download='garden-event-'+e.id+'.png'
      a.href=ref.current!.toDataURL()
      a.click()
    }}>Download poster</button>}
  </>
}

export default function Events({profile,personal,csrf,tab,view,target}:{view?:string,target?:number,profile:number,personal:boolean,csrf:string,tab:string}){
  const [data,set]=useState<Calendar>({events:[],groups:{}})
  const [editing,edit]=useState<Occasion|null|undefined>()
  const [filter,choose]=useState(view&&view!=='detail'?view:'All')
  const [busy,wait]=useState(false)
  const [notice,status]=useState('')
  const panel=useRef<HTMLDetailsElement>(null)
  const entries=Object.entries(data.groups)
  async function refresh(action='',id=0,fields=new FormData()){
    wait(true)
    status('')
    try{
      if(action){
        fields.set('profile',String(profile))
        fields.set('id',String(id))
        fields.set('action',action)
        const response=await fetch(api,{method:'POST',headers:{'X-CSRFToken':csrf},body:fields})
        if(!response.ok){status((await response.json()).error);return}
        edit(undefined)
        if(['create','edit','cancel'].includes(action)){choose('Hosting');location.hash='events/Hosting'}
        status(action==='forward'?'Poster shared with group.':'Updated.')
      }
      const res=await fetch(api)
      const json=await res.json()
      if(!res.ok){set({events:[],groups:{}});status(json.error);return}
      set(json)
    }catch{status('Could not refresh events. Try again.')}
    finally{wait(false)}
  }
  useEffect(()=>{void refresh()},[])
  function save(e:FormEvent<HTMLFormElement>){
    e.preventDefault()
    const f=new FormData(e.currentTarget)
    for(const key of ['start','end'])f.set(key,new Date(String(f.get(key))).toISOString())
    void refresh(editing?'edit':'create',editing?.id,f)
  }
  const upcoming=data.events.filter(e=>tab.startsWith('group:')?e.groups.includes(tab.slice(6)):
    tab==='groups'?e.groups.length>0:tab==='public'?e.public:['home','latest'].includes(tab)).slice(0,3)
  const list=data.events.filter(e=>filter==='All'||(filter==='Hosting'&&e.own)||
    (filter==='Going'&&e.attending)||(filter==='Nearby'&&e.km!==null)||
    (filter==='Invitations'&&!e.public&&!e.own))
  function card(e:Occasion){
    const art=({Fair:2,Showcase:25,Workshop:0,Competition:4,Meetup:20} as Record<string,number>)[e.category]||18
    return <a className="tile" key={e.id} href={'#events/detail/'+e.id}>
      <span className="media"><img src={cover(art)} alt=""/><b>{tab?'Event':e.category}</b></span>
      <span className="caption"><strong>{e.title}</strong><small>{when(e.start)}</small><small>{e.public?e.organiser:'Group only'} {e.km!==null?'· '+e.km+' km':''}</small></span>
    </a>
  }
  if(tab)return <>{upcoming.map(card)}</>
  return <fieldset className="space-y-5" disabled={busy}>
      <div className="title"><h1>{editing!==undefined?editing?'Edit event':'Create event':target?'Event details':'Events'}</h1>
      <div className="flex gap-3">
        <button onClick={()=>edit(null)}>Create event</button>
        <button className="link" onClick={()=>refresh()}>Refresh</button>
      </div></div>
      <p role="status">{notice}</p>
      {editing!==undefined?<form key={editing?.id||0} onSubmit={save}>
        <label>Event title<input required maxLength={90} name="title" defaultValue={editing?.title}/></label>
        <label>Event type<select name="category" defaultValue={editing?.category}>
          {(personal?['Fair','Showcase']:['Fair','Showcase','Workshop','Competition','Meetup']).map(k=><option key={k}>{k}</option>)}
        </select></label>
        <label>Invitation design<select name="theme" defaultValue={editing?.theme}>
          <option value="Leaf">Leaf · forest green</option><option value="Harvest">Harvest · terracotta</option>
        </select></label>
        <label>Starts (local time)<input type="datetime-local" required name="start" defaultValue={editing?local(editing.start):''}/></label>
        <label>Ends (local time)<input type="datetime-local" required name="end" defaultValue={editing?local(editing.end):''}/></label>
        <label>Venue<input name="venue" required maxLength={140} defaultValue={editing?.venue}/></label>
        <label>Details and participation rules<textarea name="details" className="w-full border rounded p-2" maxLength={1500} defaultValue={editing?.details}/></label>
        {personal?<><strong>Invite selected groups only</strong>
          {!entries.length&&<p>Join a group and refresh Events to send invitations.</p>}
          {entries.map(([id,name])=><label key={id}><input type="checkbox" className="w-auto! inline! mr-2" value={id}
            name="groups" defaultChecked={editing?.groups.includes(id)}/>{name}</label>)}
        </>:<>
          <p>This event is public. Add the venue coordinates to appear in Nearby.</p>
          <label>Latitude<input name="lat" type="number" step="any" min="-90" max="90" defaultValue={editing?.lat??''}/></label>
          <label>Longitude<input name="lon" type="number" step="any" min="-180" max="180" defaultValue={editing?.lon??''}/></label>
        </>}
        <button>{editing?'Update event':personal?'Send invitations':'Publish event'}</button>
        <button type="button" className="link" onClick={()=>edit(undefined)}>Discard changes</button>
      </form>:<>
        {target?<a href="#events">← All events</a>:<select aria-label="Event filter" value={filter} onChange={e=>location.hash=e.target.value==='All'?'events':'events/'+e.target.value}>
          {(personal?['All','Hosting','Going','Invitations','Nearby']:['All','Hosting']).map(v=><option key={v}>{v}</option>)}
        </select>}
        {filter==='Nearby'&&data.locationError&&<p>Distances unavailable.</p>}
        {!busy&&!(target?list.some(e=>e.id===target):list.length)&&<Empty pic={20}>No upcoming events here yet.</Empty>}
        {!target&&<div className="tiles">{list.map(card)}</div>}
        {list.filter(e=>e.id===target).map(e=><article id={'event-'+e.id} key={e.id} className="single my-4 bg-white p-4 rounded-xl space-y-3">
          <small>{e.public?'Public':'Invitation only'} · {e.category} {e.km!==null?'· '+e.km+' km':''}</small>
          <h2>{e.title}</h2>
          <p>Hosted by {e.organiser} · {e.venue}</p>
          <p>{when(e.start)} – {when(e.end)}</p>
          <p className="whitespace-pre-wrap">{e.details}</p>
          <details><summary>View poster</summary><Poster event={e}/></details>
          <p>{e.count} registered</p>
          {e.own?<><details><summary>Participants</summary>
            {e.guests.map((name,i)=><p key={i}>{name}</p>)}</details>
            <button onClick={()=>{edit(e);window.scrollTo(0,0)}}>Edit</button>
            <button className="link ml-3" onClick={()=>confirm('Cancel this event and remove all registrations?')&&refresh('cancel',e.id)}>Cancel event</button>
          </>:personal&&<button onClick={()=>refresh(e.attending?'withdraw':'join',e.id)}>
            {e.attending?'Withdraw':'Register'}</button>}
          {personal&&e.public&&entries.length>0&&<details><summary>Forward poster to group</summary>
            {entries.map(([id,name])=><button key={id} className="link mr-3" disabled={e.groups.includes(id)} onClick={()=>{
              const f=new FormData();f.set('group',id);void refresh('forward',e.id,f)
            }}>{name}{e.groups.includes(id)?' ✓':''}</button>)}</details>}
        </article>)}
      </>}
  </fieldset>
}
