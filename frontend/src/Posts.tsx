import {useState,useEffect,useRef,type FormEvent} from 'react'

type Post = {id:number,author:string,own:boolean,kind:string,title:string,body:string,
  public:boolean,groups:number[],draft:boolean,photo:string,likes:number,liked:boolean,saved:boolean}
type Result = {groups:Record<string,string>,posts:Post[],next?:string}
const feeds=['home','public','trending']
const api='/api/core/posts/'
const photo=(p:Post)=>api+p.id+'/photo/?v='+encodeURIComponent(p.photo)

export default function Posts({profile,personal,csrf}:{profile:number,personal:boolean,csrf:string}) {
  const link = new URLSearchParams(location.search).get('post')
  const [tab,setTab]=useState(link?'link':'home')
  const [fresh,setFresh]=useState(false)
  const [pagingError,setPagingError]=useState(false)
  const more=useRef<HTMLButtonElement>(null)
  const sequence=useRef(0)
  const [data,setData]=useState<Result>({groups:{},posts:[]})
  const [editing,setEditing]=useState<Partial<Post>|null>(null)
  const [open,setOpen]=useState(false)
  const [busy,setBusy]=useState(false)
  const [notice,setNotice]=useState('')
  const top=useRef<HTMLFieldSetElement>(null)
  const groups=Object.entries(data.groups)
  async function load(view:string,cursor?:string) {
    const seq=++sequence.current
    setBusy(true)
    setPagingError(false)
    if(!cursor) setFresh(false)
    try {
      const query = new URLSearchParams({tab:view,id:link||''})
      if(cursor) query.set('cursor',cursor)
      if(view.startsWith('group:')) {
        query.set('tab','group')
        query.set('group',view.slice(6))
      }
      const response=await fetch(api+'?'+query)
      const json=await response.json()
      if(seq!==sequence.current) return
      if(!response.ok) {setPagingError(true);setNotice(json.error);return}
      setTab(view)
      setData(old=>cursor?{...json,posts:[...old.posts,...json.posts]}:json)
    } catch {setPagingError(true);setNotice('Could not load posts. Try refreshing.')}
    finally {if(seq===sequence.current) setBusy(false)}
  }
  useEffect(()=>{void load(tab)},[])
  useEffect(()=>{
    const stream=new EventSource('/api/core/updates/')
    let connected=false
    stream.onopen=()=>{if(connected)setFresh(true);connected=true}
    stream.onmessage=()=>setFresh(true)
    return ()=>stream.close()
  },[])
  useEffect(()=>{
    if(!fresh||busy||editing||!feeds.includes(tab)||data.posts.length>12||window.scrollY>300) return
    const timer=setTimeout(()=>void load(tab),500)
    return ()=>clearTimeout(timer)
  },[fresh,busy,editing,tab,data])
  useEffect(()=>{
    if(!more.current||!data.next||busy||pagingError||editing) return
    const observer=new IntersectionObserver(([item])=>{
      if(item.isIntersecting) void load(tab,data.next)
    })
    observer.observe(more.current)
    return ()=>observer.disconnect()
  },[data,busy,tab,pagingError,editing])
  function edit(p:Partial<Post>) {
    setEditing(p)
    setOpen(!personal || !!p.public)
    setNotice('')
    void load(tab)
    top.current?.scrollIntoView()
  }
  async function act(action:string,p:Partial<Post>,form=new FormData()) {
    setNotice('')
    setBusy(true)
    form.set('profile',String(profile))
    form.set('action',action)
    if(p.id) form.set('id',String(p.id))
    if(!form.get('photo') || !(form.get('photo') as File).size) form.delete('photo')
    try {
      const response=await fetch(api,{method:'POST',headers:{'X-CSRFToken':csrf},body:form})
      const json=await response.json()
      if(!response.ok) {setNotice(json.error);return}
      if(action==='draft'||action==='publish') {
        setEditing(null)
        await load(action==='draft'?'drafts':'mine')
      } else if(feeds.includes(tab) && ['like','unlike','save','unsave'].includes(action)) {
        setData(old=>({...old,posts:old.posts.map(row=>row.id!==p.id?row:{
          ...row,
          ...(action.endsWith('like')
            ? {liked:action==='like',likes:Math.max(0,row.likes+(action==='like'?1:-1))}
            : {saved:action==='save'})
        })}))
      } else {
        await load(tab)
        if(action==='forward') setNotice('Shared with group.')
      }
    } catch {setNotice('Could not confirm this change. Refresh before retrying.')}
    finally {setBusy(false)}
  }
  function submit(e:FormEvent<HTMLFormElement>) {
    e.preventDefault()
    const button=(e.nativeEvent as SubmitEvent).submitter as HTMLButtonElement
    void act(button?.value||'draft',editing!,new FormData(e.currentTarget))
  }
  async function share(p:Post) {
    const url=location.origin+'/?post='+p.id
    try {
      if(navigator.share) await navigator.share({url})
      else {await navigator.clipboard.writeText(url);setNotice('Link copied. Audience unchanged.')}
    } catch {setNotice('Share link: '+url)}
  }
  return <fieldset disabled={busy} ref={top} className="min-w-0 space-y-4">
    <div className="flex items-center justify-between flex-wrap gap-2">
      <h2>Garden posts</h2>
      {!editing && <button onClick={()=>edit({kind:'photo'})}>+ Create post</button>}
    </div>
    {notice && <p role="status" className="sticky top-2 bg-amber-100 p-3 rounded-xl">{notice}</p>}
    {editing ? <form onSubmit={submit}>
      <label>Post type<select name="kind" defaultValue={editing.kind}
        onChange={e=>setEditing({...editing,kind:e.target.value})}>
        {['photo','blog'].filter(k=>!editing.id||editing.kind===k).map(k=>
          <option key={k} value={k}>{k==='photo'?'Photo':'Blog'}</option>)}
      </select></label>
      <label>Title<input name="title" maxLength={120} defaultValue={editing.title}/></label>
      <label>{editing.kind==='photo'?'Caption':'Article'}
        <textarea name="body" maxLength={20000} rows={editing.kind==='photo'?3:10}
          className="block w-full border rounded-lg p-3" defaultValue={editing.body}/>
      </label>
      {editing.photo && <img className="max-h-48" src={photo(editing as Post)} alt="Current upload"/>}
      <label>{editing.photo?'Replace photo':'Photo'} · up to 5 MB
        <input type="file" name="photo" accept="image/jpeg,image/png,image/webp"/>
      </label>
      <label>Audience<select name="audience" value={open?'public':'groups'} onChange={e=>setOpen(e.target.value==='public')}>
        {personal && <option value="groups">Selected groups</option>}
        <option value="public">Everyone on Garden Tile</option>
      </select></label>
      {!open && <>
        {!groups.length && <p>Join a group below or choose everyone.</p>}
        {groups.map(([id,name])=><label key={id} className="flex items-center gap-2">
          <input type="checkbox" className="w-auto!" name="groups" value={id}
            defaultChecked={editing.groups?.includes(Number(id))}/>{name}</label>)}
      </>}
      <div className="flex gap-4 flex-wrap">
        <button value="publish">{editing.id&&!editing.draft?'Update post':'Publish'}</button>
        {(!editing.id||editing.draft) && <button value="draft" className="link">Save draft</button>}
        <button type="button" className="link" onClick={()=>setEditing(null)}>Cancel</button>
      </div>
    </form> : <>
      <nav className="flex flex-wrap gap-4">
        {Object.entries({home:'For you',public:'Public',trending:'Trending',latest:'Latest',mine:'My posts',saved:'Saved',drafts:'Drafts'}).map(([key,label])=>
          <button key={key} className={'link '+(tab===key?'font-bold':'')} onClick={()=>{setNotice('');void load(key)}}>{label}</button>)}
        <button className="link" onClick={()=>{setNotice('');void load(tab)}}>Refresh</button>
      </nav>
      {fresh && feeds.includes(tab) && <button className="sticky top-2" onClick={()=>{void load(tab);top.current?.scrollIntoView()}}>Refresh feed</button>}
      {tab==='home' && <p className="text-sm">Your posts, groups and organisations you follow</p>}
      {tab==='trending' && <p className="text-sm">Public posts ranked by likes and recency</p>}
      {personal && <select aria-label="Group posts" value={tab.startsWith('group:')?tab:''}
        onChange={e=>load(e.target.value||'latest')}>
        <option value="">Browse a group</option>
        {groups.map(([id,name])=><option key={id} value={'group:'+id}>{name}</option>)}
      </select>}
      {!busy && !data.posts.length && <p>{tab==='link'?'Post unavailable for this profile.':'No posts here yet.'}</p>}
      {data.posts.map(p=><article key={p.id} className="bg-white rounded-2xl p-5 space-y-3 shadow-sm">
        <p className="text-sm">{p.author} · {p.draft?'Private draft':p.public?'Public':p.groups.map(id=>data.groups[id]).join(', ')||'Restricted'}</p>
        {p.title && <h2>{p.title}</h2>}
        {p.photo && <img loading="lazy" className="w-full rounded-xl" src={photo(p)} alt={p.title||'Garden photo'}/>}
        <p className="whitespace-pre-wrap">{p.body}</p>
        <div className="flex flex-wrap gap-4">
          {!p.draft && <>
            <button className="link" onClick={()=>act(p.liked?'unlike':'like',p)}>{p.liked?'Unlike':'Like'} · {p.likes}</button>
            <button className="link" onClick={()=>share(p)}>Share link</button>
            <button className="link" onClick={()=>act(p.saved?'unsave':'save',p)}>{p.saved?'Unsave':'Save'}</button>
          </>}
          {p.own && <>
            <button className="link" onClick={()=>edit(p)}>Edit</button>
            <button className="link" onClick={()=>confirm('Delete this post permanently?')&&act('delete',p)}>Delete</button>
          </>}
        </div>
        {p.public&&!p.draft&&groups.length>0 && <details><summary>Forward to group</summary>
          {groups.map(([id,name])=><button key={id} className="link mr-4" onClick={()=>{
            const f=new FormData();f.set('group',id);void act('forward',p,f)
          }}>{name}</button>)}
        </details>}
      </article>)}
      {data.next && <button ref={more} onClick={()=>load(tab,data.next)}>Load more</button>}
    </>}
  </fieldset>
}
