import {useState,type FormEvent} from 'react'

type Idea={name:string,reasons:string[],care:string}
type Result={basis:string,area:string|null,band:string|null,warnings:string[],suggestions:Idea[]}
type Props={profile:number,csrf:string,names:string[],add:(name:string,space:string)=>Promise<boolean>}

export default function Recommendations({profile,csrf,names,add}:Props){
  const [space,setSpace]=useState('Balcony')
  const [climate,setClimate]=useState('auto')
  const [area,setArea]=useState(true)
  const [result,setResult]=useState<Result>()
  const [message,status]=useState('')
  const [busy,wait]=useState(false)
  async function submit(e:FormEvent<HTMLFormElement>){
    e.preventDefault()
    const fields=new FormData(e.currentTarget)
    fields.set('profile',String(profile))
    setResult(undefined)
    status('')
    wait(true)
    try{
      const res=await fetch('/api/core/recommendations/',{method:'POST',body:fields,headers:{'X-CSRFToken':csrf}})
      const data=await res.json()
      if(res.ok)setResult(data)
      else status(data.error)
    }catch{status('Could not get recommendations. Please retry.')}
    finally{wait(false)}
  }
  return <details open className="rounded-xl bg-white p-4 my-4">
    <summary>What should I grow?</summary>
    <fieldset disabled={busy} className="min-w-0">
      <form onSubmit={submit} onChange={()=>{setResult(undefined);status('')}}>
        <label>Growing space<select name="space" value={space} onChange={e=>setSpace(e.target.value)}>
          <option>Balcony</option><option>Outdoor</option><option>Indoor</option>
        </select></label>
        {space==='Indoor'?<p>Suggestions assume bright, indirect indoor light.</p>:<>
          <label>Sunlight<select name="light"><option value="sun">Full sun</option>
            <option value="partial">Part sun</option></select></label>
          <label>Growing conditions<select name="climate" value={climate} onChange={e=>setClimate(e.target.value)}>
            <option value="auto">Estimate from area and season</option>
            <option value="cool">Cool</option><option value="mild">Mild</option><option value="warm">Warm</option>
          </select></label>
        </>}
        <label className="flex items-start gap-2"><input type="checkbox" name="area" value="yes" className="w-auto!"
          checked={area} onChange={e=>setArea(e.target.checked)}/>Use my saved area and nearby growing trends</label>
        {area&&space!=='Indoor'&&climate==='auto'&&
          <label className="flex items-start gap-2"><input className="w-auto!" name="weather" type="checkbox" value="yes"/>
            Share rounded coordinates with Open-Meteo for a seven-day forecast</label>}
        <button>{busy?'Finding plants…':'Suggest plants'}</button>
      </form>
      <p role="status">{message}</p>
      {result&&<div className="space-y-3">
        {result.warnings.map(w=><p key={w}>{w}</p>)}
        <p className="font-semibold">{result.area&&result.area+' · '}{result.basis}
          {result.band&&' · '+result.band}</p>
        {space!=='Indoor'&&<p className="text-sm">These are starting points. Check local frost dates, elevation and conditions before planting.</p>}
        {!result.suggestions.length&&<p>No matches for these conditions. Try an indoor space or check again later.</p>}
        {result.suggestions.map(idea=>{
          const added=names.includes(idea.name.toLowerCase())
          return <article key={idea.name} className="rounded-xl p-4 bg-emerald-50 space-y-2">
            <h3 className="font-serif text-2xl">{idea.name}</h3>
            <p className="text-sm font-medium">{idea.reasons.join(' · ')}</p>
            <p>{idea.care}</p>
            <button disabled={added} onClick={async()=>{
              if(await add(idea.name,space))status(idea.name+' added to My Garden.')
            }}>{added?'In My Garden':'+ Add to My Garden'}</button>
          </article>
        })}
        <small>Local catalogue · <a className="underline" href="https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-herbs" target="_blank" rel="noreferrer">Growing guide</a>
          {' · '}<a className="underline" href="https://open-meteo.com/" target="_blank" rel="noreferrer">Weather by Open-Meteo</a></small>
      </div>}
    </fieldset>
  </details>
}
