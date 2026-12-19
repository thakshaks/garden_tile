import {useState, type FormEvent} from 'react'

type Centre={label:string,lat:number,lon:number}
type Area=Centre & {radius:number,share:boolean}
type Place={name:string,kind:string,lat:number,lon:number,km:number,ends:string|null}
type Discovery={area:Area|null,places:Place[],trends:string[]}
const mapLink=(p:{lat:number,lon:number})=>'https://www.openstreetmap.org/#map=14/'+p.lat+'/'+p.lon

export default function Nearby({profile,csrf}:{profile:number,csrf:string}){
  const [data,setData]=useState<Discovery>()
  const [point,choose]=useState<Centre>()
  const [matches,setMatches]=useState<Centre[]>([])
  const [radius,setRadius]=useState(10)
  const [share,setShare]=useState(false)
  const [status,message]=useState('')
  const [busy,setBusy]=useState(false)
  const area=data?.area
  async function call(action:string,query=''){
    message('')
    setBusy(true)
    setMatches([])
    const fields=new URLSearchParams({action,profile:String(profile),query})
    if(action==='save'&&point){
      fields.set('lat',point.lat.toFixed(2))
      fields.set('lon',point.lon.toFixed(2))
      fields.set('label',point.label)
      fields.set('radius',String(radius))
      fields.set('share',share?'yes':'no')
    }
    try{
      const res=await fetch('/api/core/location/',action==='read'?{}:{
        method:'POST',headers:{'X-CSRFToken':csrf},body:fields})
      const result=await res.json()
      if(!res.ok){message(result.error);return}
      if(action==='search'){
        setMatches(result.matches)
        if(!result.matches.length)message('No matches. Try a city and state.')
        return
      }
      setData(result)
      choose(result.area||undefined)
      setRadius(result.area?.radius||10)
      setShare(result.area?.share||false)
      if(action==='clear')message('Area and sharing preference removed.')
      if(action==='save')message('Area saved.')
    }catch{message('Could not reach Location. Please refresh.')}
    finally{setBusy(false)}
  }
  function locate(){
    if(!navigator.geolocation){message('Use a city or enter coordinates instead.');return}
    setBusy(true)
    navigator.geolocation.getCurrentPosition(({coords})=>{
      select({lat:Number(coords.latitude.toFixed(2)),lon:Number(coords.longitude.toFixed(2)),label:'Device area'})
      setBusy(false)
    },()=>{
      message('Location unavailable. Search by city or enter coordinates instead.')
      setBusy(false)
    },{timeout:10000,enableHighAccuracy:false})
  }
  function select(c:Centre){
    choose(c)
    setMatches([])
    message('Review your area and save to update results.')
  }
  function manual(e:FormEvent<HTMLFormElement>){
    e.preventDefault()
    const form=new FormData(e.currentTarget)
    select({label:'Selected area',lat:Number(Number(form.get('lat')).toFixed(2)),
            lon:Number(Number(form.get('lon')).toFixed(2))})
  }
  return <details open className="rounded-2xl bg-emerald-50 p-5"
    onToggle={e=>{if(e.currentTarget.open&&!data&&!busy)void call('read')}}>
    <summary className="font-serif text-2xl">Nearby</summary>
    <fieldset disabled={busy} className="space-y-4 min-w-0 mt-4">
      <p>Location is optional. We round coordinates to two decimals before saving. You can leave this section empty.</p>
      <button onClick={locate}>Use my location</button>
      <form onSubmit={e=>{e.preventDefault();void call('search',String(new FormData(e.currentTarget).get('q')) )}}>
        <label>City or neighbourhood<input required name="q" minLength={2} maxLength={100} placeholder="Pune, Maharashtra"/></label>
        <small>Search sends this text to OpenStreetMap Nominatim. Avoid private addresses.</small>
        <button>Search areas</button>
      </form>
      {matches.map((m,i)=><button key={i} className="link block text-left" onClick={()=>select(m)}>{m.label}</button>)}
      <details><summary>Enter coordinates manually</summary>
        <form onSubmit={manual}>
          <label>Latitude<input name="lat" type="number" required step="any" min="-90" max="90"/></label>
          <label>Longitude<input name="lon" type="number" required step="any" min="-180" max="180"/></label>
          <button>Choose area</button>
        </form>
      </details>
      {point&&<>
        <p><strong>{point.label}</strong> · {point.lat}, {point.lon}</p>
        <a className="underline" href={mapLink(point)} target="_blank" rel="noreferrer">Preview on OpenStreetMap ↗</a>
        <label className="block">Search radius<select value={radius} onChange={e=>setRadius(Number(e.target.value))}>
          {[2,5,10,25,50].map(n=><option key={n} value={n}>{n} km</option>)}
        </select></label>
        <label className="flex gap-3 items-start">
          <input type="checkbox" className="w-auto! shrink-0" checked={share} onChange={e=>setShare(e.target.checked)}/>
          Include my garden’s plant names in local trends. No notes, photos or profile details are shown.
        </label>
        <button onClick={()=>call('save')}>Save area and preferences</button>
      </>}
      {area&&<button className="link block" onClick={()=>call('clear')}>Forget area and stop sharing</button>}
      <p role="status">{busy?'Working…':status}</p>
      {area&&<>
        <h3 className="font-semibold">Within {area.radius} km of {area.label}</h3>
        <button className="link" onClick={()=>call('read')}>Refresh saved area</button>
        <h4 className="font-semibold">Growing nearby</h4>
        {data.trends.length?<div className="flex gap-2 flex-wrap">{data.trends.map(name=>
          <span key={name} className="rounded-full bg-white px-3 py-1 capitalize">{name}</span>)}</div>:
          <p>Plants appear once three other gardeners in this area share the same plant name.</p>}
        {['shop','nursery','event'].map((kind,i)=>{
          const items=data.places.filter(p=>p.kind===kind)
          return <section key={kind}><h4 className="font-semibold">{['Shops','Nurseries','Events'][i]}</h4>
            {items.length===0&&<p>No nearby listings yet.</p>}
            {items.map((p,j)=><a className="block underline py-2" key={j} target="_blank" rel="noreferrer" href={mapLink(p)}>
              {p.name} · ~{p.km} km {p.ends?'· Ends '+new Date(p.ends).toLocaleString():''} ↗</a>)}
          </section>
        })}
      </>}
      <a className="block text-xs underline" href="https://www.openstreetmap.org/copyright" target="_blank" rel="noreferrer">© OpenStreetMap contributors</a>
    </fieldset>
  </details>
}
