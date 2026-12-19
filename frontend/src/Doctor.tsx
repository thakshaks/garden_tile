import {useEffect,useState,type FormEvent} from 'react'

const labels={
  possible_issue:'Possible issue',
  no_obvious_issue:'No obvious issue visible',
  uncertain:'Inconclusive',
  needs_photo:'Another photo needed'
}
export type Assessment={model:string,status:keyof typeof labels,observations:string[],
  possible_causes:string[],care:string[],questions:string[],supplies:string[]}
const api='/api/core/doctor/'

function Supplies({terms}:{terms:string[]}){
  const [matches,setMatches]=useState<string[]>()
  const [error,status]=useState('')
  async function find(){
    try{
      const res=await fetch('/api/core/market/')
      if(!res.ok)throw Error()
      const {items,stores}=await res.json()
      const rows:string[]=[]
      for(const s of stores){
        if(s.km===null)continue
        for(const i of items){
          if(s.seller===i.seller&&i.available&&terms.some(t=>i.name.toLowerCase().includes(t))){
            rows.push(i.name+' · '+s.name+' · '+s.km+' km · '+i.contact)
          }
        }
      }
      setMatches(rows)
    }catch{status('Marketplace unavailable.')}
  }
  return <div>
    <button className="link" onClick={find}>Find nearby supplies · {terms.join(', ')}</button>
    <p>{error}</p>
    {matches?.map((row,i)=><p key={i}>{row}</p>)}
    {matches?.length===0&&<p>No matches in your saved radius. Check Nearby and Marketplace.</p>}
  </div>
}

export function Report({report:r}:{report:Assessment}){
  const sections:[string,string[]][]=[['Visible signs',r.observations],['Possible causes',r.possible_causes],
    ['Care steps',r.care],['What to check next',r.questions]]
  return <article className="space-y-3 p-4 bg-emerald-50 rounded-xl">
    <h3 className="text-xl font-serif">{labels[r.status]}</h3>
    {sections.map(([heading,items])=>items.length>0&&<section key={heading}>
      <strong>{heading}</strong>
      <ul className="list-disc pl-5">{items.map((item,i)=><li key={i}>{item}</li>)}</ul>
    </section>)}
    <p className="text-sm">Photo assessment by {r.model}. Confirm suspected diseases with a local plant expert before treatment.</p>
    {r.supplies.length>0&&<Supplies terms={r.supplies}/>}
  </article>
}

type Props={profile:number,csrf:string,plant:number,name:string,refresh:()=>void,
  remind:(fields:FormData)=>Promise<boolean>}
export default function Doctor({profile,csrf,plant,name,refresh,remind}:Props){
  const [ready,setReady]=useState<boolean>()
  const [message,status]=useState('')
  const [report,setReport]=useState<Assessment>()
  const [busy,wait]=useState(false)
  const [preview,show]=useState('')
  useEffect(()=>()=>{if(preview)URL.revokeObjectURL(preview)},[preview])
  async function check(){
    status('')
    try{
      const res=await fetch(api)
      if(!res.ok)throw Error()
      setReady((await res.json()).configured)
    }catch{status('Plant Doctor is unavailable. Reopen to retry.')}
  }
  async function analyse(e:FormEvent<HTMLFormElement>){
    e.preventDefault()
    const form=e.currentTarget
    const fields=new FormData(form)
    fields.set('profile',String(profile))
    fields.set('plant',String(plant))
    const d=new Date()
    fields.set('day',new Date(d.getTime()-d.getTimezoneOffset()*60000).toISOString().slice(0,10))
    status('Analysing your photo…')
    wait(true)
    setReport(undefined)
    try{
      const res=await fetch(api,{method:'POST',headers:{'X-CSRFToken':csrf},body:fields})
      const result=await res.json()
      if(!res.ok){status(result.error);return}
      setReport(result.assessment)
      status(result.saved?'Photo and report saved in your journal.':'Report not saved. It will disappear when you leave this plant.')
      if(result.saved)refresh()
      form.reset()
      show('')
    }catch{status('No response received. Check your journal before retrying.')}
    finally{wait(false)}
  }
  return <details open className="rounded-xl bg-white p-4" onToggle={e=>{if(e.currentTarget.open)void check()}}>
    <summary>Plant Doctor</summary>
    <p className="mt-3">Photograph {name} in daylight. Include the affected leaves and keep faces and personal details out of the frame.</p>
    {ready===false&&<p className="bg-amber-50 p-3 my-3">Vision analysis is not configured. Set OPENAI_API_KEY for Plant Doctor and restart the service. No photo has been sent.</p>}
    <fieldset disabled={busy}>
      <form onSubmit={analyse}>
        <label>Plant photo · JPEG, PNG or WebP up to 5 MB
          <input type="file" required name="photo" accept="image/jpeg,image/png,image/webp" onChange={e=>{
            const file=e.target.files?.[0]
            if(file&&file.size>5242880){status('Choose a photo up to 5 MB.');e.target.value='';show('');return}
            show(file?URL.createObjectURL(file):'')
          }}/>
        </label>
        {preview&&<img src={preview} alt="Photo for assessment" className="rounded-xl max-h-64 object-contain"/>}
        <label>Symptoms and care history (optional)
          <textarea className="w-full p-2 border rounded" name="symptoms" maxLength={1000} placeholder="When did symptoms start? How often do you water?"/>
        </label>
        <label><input className="inline! w-auto! mr-2" required type="checkbox" name="consent" value="yes"/>
          Send this photo, plant name and notes to OpenAI for analysis.</label>
        <label><input className="inline! w-auto! mr-2" type="checkbox" name="save" value="yes"/>
          Save the photo, notes and report to my private journal.</label>
        <button disabled={!ready||!preview}>Analyse photo</button>
      </form>
    </fieldset>
    <p role="status">{message}</p>
    {report&&<>
      <Report report={report}/>
      <form onSubmit={async e=>{
        e.preventDefault()
        const f=new FormData(e.currentTarget)
        f.set('task','Check plant condition after Plant Doctor review')
        f.set('interval','0')
        if(await remind(f))status('Follow-up scheduled in Care reminders.')
      }}>
        <label>Follow-up date and time<input type="datetime-local" required name="due"/></label>
        <button>Schedule follow-up</button>
      </form>
    </>}
  </details>
}
