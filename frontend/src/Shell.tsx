import {useEffect,useState,useRef,type ReactNode} from 'react'
import {Sprout,LayoutGrid,Users,Store,CalendarDays,Menu,Search,Bell,X,BookOpen,Images,ClipboardPlus,MapPin,Bookmark,UserRound,FileText,ShoppingBasket,Leaf,Mail,CalendarCheck,Plus, type LucideIcon} from 'lucide-react'
import Garden from './Garden'
import Nearby from './Nearby'
import Community from './Community'
import Posts from './Posts'
import Market from './Market'
import Events from './Events'

type Link=[string,string,LucideIcon]
const sections:Link[]=[['garden','Personal Space',Sprout],['feed','Feeds',LayoutGrid],['community','Community',Users],['market','Market',Store],['events','Events',CalendarDays]]
const menus:Record<string,Link[]>={
  garden:[['','My Garden',LayoutGrid],['journal','Journal',BookOpen],['suggest','Suggestions',Leaf],['doctor','Plant Doctor',ClipboardPlus],['reminders','Reminders',Bell],['gallery','Gallery',Images],['nearby','Nearby',MapPin]],
  community:[['','My groups',Users],['invites','Invitations',Mail],['orgs','Organisations',Sprout]],
  market:[['','Local market',LayoutGrid],['near','Nearby',MapPin],['shop','Shops',Store],['nursery','Nurseries',Sprout],['produce','Group produce',ShoppingBasket],['mine','My listings',FileText]],
  events:[['','All events',CalendarDays],['Nearby','Nearby',MapPin],['Going','Going',CalendarCheck],['Invitations','Invitations',Mail],['Hosting','Hosting',Plus]],
  profile:[['','My profile',UserRound],['mine','My posts',FileText],['saved','Saved posts',Bookmark],['drafts','Drafts',BookOpen]]
}
export const cover=(id:number)=>'/garden/'+id+'.jpg'
export function Brand(){return <span className="brand"><Sprout/>Garden Tile</span>}
export function Empty({children,pic=3}:{children:ReactNode,pic?:number}){
  return <div className="empty"><img src={cover(pic)} alt=""/><div>{children}</div></div>
}
type Hit={name:string,href:string,detail:string}
function Finder({alerts,personal,business}:{alerts:boolean,personal:boolean,business:boolean}){
  const [hits,setHits]=useState<Hit[]>([])
  const [query,setQuery]=useState('')
  const [loading,wait]=useState(true)
  const [missing,failed]=useState(false)
  useEffect(()=>{
    const paths=business?['market']:alerts?(personal?['garden','community','events']:['events']):['posts','events',...(personal?['market','garden','community']:[])]
    Promise.all(paths.map(async path=>{
      const found:Hit[]=[]
      function add(name:string,href:string,detail:string){found.push({name,href:'#'+href,detail})}
      try{
        const response=await fetch('/api/core/'+path+'/')
        if(!response.ok)throw Error()
        const d=await response.json()
        for(const p of d.plants||[]){
          if(!alerts)add(p.name,'garden/journal/'+p.id,'My Garden')
          else for(const r of p.reminders)if(r.notified)add(p.name+' · '+r.task,'garden/reminders/'+p.id,'Care due')
        }
        for(const g of d.invites||[])add(g.name,'community/invites','Invitation')
        for(const g of d.groups instanceof Array?d.groups:[])if(!alerts)add(g.name,'community/group/'+g.id,'Group')
        for(const e of d.events||[])if(!alerts||e.own||e.attending||!e.public)add(e.title,'events/detail/'+e.id,new Date(e.start).toLocaleDateString())
        for(const p of d.posts||[])add(p.title||p.body||p.author,'feed/post/'+p.id,p.author)
        for(const s of d.stores||[])add(s.name,'market/store/'+s.seller,s.kind)
        for(const i of d.items||[])add(i.name,'market/item/'+i.id,i.sellerName)
      }catch{failed(true)}
      return found
    })).then(rows=>{setHits(rows.flat());wait(false)})
  },[])
  const results=hits.filter(h=>(h.name+' '+h.detail).toLowerCase().includes(query.toLowerCase()))
  return <><h1>{alerts?'Notifications':'Search Garden Tile'}</h1>
    {!alerts&&<input autoFocus type="search" placeholder="Search plants, groups, posts and more" value={query} onChange={e=>setQuery(e.target.value)}/>}
    {missing&&<p>Some sections could not be loaded.</p>}
    {loading?'Loading…':results.length?results.map((h,i)=><a className="hit" key={i} href={h.href}><strong>{h.name}</strong><small>{h.detail}</small></a>):<p>{alerts?'You’re all caught up.':'No matches yet.'}</p>}
  </>
}
export default function Shell({profile,csrf,children}:{profile:{id:number,name:string,kind:string},csrf:string,children:ReactNode}){
  const personal=profile.kind==='personal',business=profile.kind==='business'
  const [hash,setHash]=useState(location.hash)
  const modal=useRef<HTMLDialogElement>(null)
  const [popup,pop]=useState<'menu'|'alerts'|'search'|null>(null)
  const nav=sections.filter(([id])=>personal||(business?id==='market':['feed','events','community'].includes(id)))
  const [key,sub='',raw]=hash.slice(1).split('/')
  const page=key==='profile'||nav.some(([id])=>id===key)?key:business?'market':'feed'
  const id=Number(raw)||0
  const links=(page==='community'&&!personal?[]:menus[page]||[]).filter(([k])=>personal||!k||(!business&&['Hosting','mine','drafts','saved'].includes(k))||(business&&['mine','shop','nursery'].includes(k)))
  const title=sections.find(([k])=>k===page)?.[1]||'Profile'
  const props={profile:profile.id,csrf,personal}
  useEffect(()=>{
    const change=()=>{setHash(location.hash);modal.current?.close();window.scrollTo(0,0)}
    window.addEventListener('hashchange',change)
    return ()=>window.removeEventListener('hashchange',change)
  },[])
  function open(view:NonNullable<typeof popup>){pop(view);modal.current?.showModal()}
  const menu=<nav className="rail"><strong>{title}</strong>{links.map(([k,label,Icon])=>
    <a href={'#'+page+(k?'/'+k:'')} key={k} aria-current={(links.some(x=>x[0]===sub)?sub:'')===k?'page':undefined}><Icon/>{label}</a>)}</nav>
  return <>
    <header className="mast">
      {!!links.length&&<button className="phone icon" aria-label="Section menu" onClick={()=>open('menu')}><Menu/></button>}
      <a href={business?'#market':'#feed'}><Brand/></a>
      <nav className="primary">{nav.map(([k,label,Icon])=><a key={k} aria-current={k===page?'page':undefined} href={'#'+k}>
        <Icon/><span className="wide">{label}</span><span className="phone">{k==='garden'?'Garden':k==='community'?'Groups':label}</span>
      </a>)}</nav>
      <button className="lookup icon" aria-label="Search" onClick={()=>open('search')}><Search/><span>Search Garden Tile</span></button>
      {!business&&<button className="icon" aria-label="Notifications" onClick={()=>open('alerts')}><Bell/></button>}
      <a className="avatar" aria-label="Profile" href="#profile">{profile.name[0].toUpperCase()}</a>
    </header>
    <dialog onClose={()=>pop(null)} ref={modal} className={popup==='menu'?'drawer':'picker'} onClick={e=>{
      if(e.target===modal.current||(e.target as Element).closest('a'))modal.current?.close()
    }}><div><button className="icon close" aria-label="Close" onClick={()=>modal.current?.close()}><X/></button>
      {popup&&(popup==='menu'?menu:<Finder key={popup+hash} alerts={popup==='alerts'} personal={personal} business={business}/>)}
    </div></dialog>
    <div className="layout">
      {!!links.length&&<aside className="wide">{menu}</aside>}
      <main key={hash} className={'page '+page}>
        {page==='feed'&&<Posts {...props} initial={sub==='post'?'link':sub||undefined} target={id}/>}
        {page==='garden'&&(sub==='nearby'?<Nearby {...props}/>:<Garden {...props} view={sub} target={id}/>)}
        {page==='market'&&<Market {...props} business={business} view={sub} target={id}/>}
        {page==='events'&&<Events {...props} tab="" view={sub} target={id}/>}
        {page==='community'&&<Community {...props} view={sub} target={id}/>}
        {page==='profile'&&(!business&&sub?<Posts {...props} initial={sub}/>:children)}
      </main>
    </div>
  </>
}
