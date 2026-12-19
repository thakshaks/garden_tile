import {cover,Empty} from './Shell'
import {useEffect,useState, type FormEvent} from 'react'

type Store={seller:number,name:string,kind:string,address:string,lat:number,lon:number,
  active:boolean,contact:string,km:number|null}
type Item={id:number,name:string,price:string,unit:string,available:boolean,photo:boolean,
  description:string,contact:string,seller:number|null,sellerName:string,own:boolean,groups:string[]}
type Data={items:Item[],stores:Store[],groups:Record<string,string>,locationError?:boolean}
const api='/api/core/market/'

export default function Market({profile,business,csrf,view,target}:{view:string,target:number,profile:number,business:boolean,csrf:string}){
  const [data,setData]=useState<Data>({items:[],stores:[],groups:{}})
  const [storeId,open]=useState(view==='store'?target:0)
  const [editor,edit]=useState<number|null>(null)
  const [storeForm,configure]=useState(false)
  const [query,search]=useState('')
  const [filter,choose]=useState(view&&view!=='store'&&view!=='item'?view:'all')
  const [stock,available]=useState(false)
  const [message,status]=useState('')
  const [busy,wait]=useState(false)
  const mine=data.stores.find(s=>s.seller===profile)
  const store=data.stores.find(s=>s.seller===storeId)
  const item=data.items.find(i=>i.id===editor)
  const matches=(text:string)=>text.toLowerCase().includes(query.trim().toLowerCase())
  const stores=data.stores.filter(s=>filter==='all'||filter===s.kind||
    (filter==='near'&&s.km!==null)||(filter==='mine'&&s.seller===profile))
  const products=data.items.filter(i=>
    (store?i.seller===store.seller:filter==='mine'?i.own:i.seller===null?
      ['all','produce'].includes(filter):stores.some(s=>s.seller===i.seller)) &&
    (!stock||i.available) && matches([i.name,i.description,i.sellerName].join(' ')))
  function visit(id:number){
    open(id);search('');available(false);choose('all');edit(null);configure(false);status('')
  }
  async function sync(fields?:FormData){
    wait(true);status('')
    try{
      if(fields){
        fields.set('profile',String(profile))
        const post=await fetch(api,{method:'POST',headers:{'X-CSRFToken':csrf},body:fields})
        if(!post.ok){status((await post.json()).error);return}
        visit(0);choose('mine');location.hash='market/mine'
      }
      const response=await fetch(api)
      const result=await response.json()
      if(!response.ok){status(result.error);setData({items:[],stores:[],groups:{}});return}
      setData(result)
      if(fields)status(fields.get('action')==='delete'?'Listing removed.':'Saved.')
    }catch{status('Could not load the marketplace. Refresh and check the photo size.')}
    finally{wait(false)}
  }
  function submit(e:FormEvent<HTMLFormElement>){
    e.preventDefault()
    const form=new FormData(e.currentTarget)
    if(((form.get('photo') as File|null)?.size||0)>5242880){status('Choose a photo up to 5 MB.');return}
    void sync(form)
  }
  useEffect(()=>{void sync()},[])
  const detail=data.items.find(i=>view==='item'&&i.id===target)
  return <fieldset disabled={busy} className="min-w-0 space-y-5">
      <div className="title"><h1>{storeForm?'Store profile':editor!==null?'Listing details':detail?'Ad details':store?.name||'Local market'}</h1>
      <div className="flex gap-2 flex-wrap">
        {business&&<button onClick={()=>{configure(true);edit(null)}}>{mine?'Manage store':'Register store'}</button>}
        {(!business||mine)&&<button onClick={()=>{configure(false);edit(0)}}>{business?'Add product':'Place ad'}</button>}
        <button className="link" onClick={()=>sync()}>Refresh</button></div>
      </div>
      <p role="status">{busy?'Updating…':message}</p>
      {storeForm?<form onSubmit={submit}>
        <input type="hidden" name="action" value="store"/>
        <label>Store name<input required name="name" maxLength={100} defaultValue={mine?.name}/></label>
        <label>Type<select name="kind" defaultValue={mine?.kind}><option value="shop">Shop</option><option value="nursery">Nursery</option></select></label>
        <label>Public address<input required name="address" maxLength={200} defaultValue={mine?.address}/></label>
        <label>Buyer contact · phone or email<input name="contact" required maxLength={120} defaultValue={mine?.contact}/></label>
        <p>Enter the public store location. These coordinates will appear on the map.</p>
        <label>Latitude<input type="number" step="any" min="-90" max="90" name="lat" required defaultValue={mine?.lat}/></label>
        <label>Longitude<input type="number" step="any" min="-180" max="180" name="lon" required defaultValue={mine?.lon}/></label>
        <button type="button" className="link" onClick={e=>{
          const form=e.currentTarget.form!
          navigator.geolocation?.getCurrentPosition(({coords})=>{
            for(const [k,v] of Object.entries({lat:coords.latitude,lon:coords.longitude})){
              const input=form.elements.namedItem(k) as HTMLInputElement
              input.value=v.toFixed(5)
            }
          },()=>status('Enter store coordinates manually.'))
        }}>Use my current location</button>
        <label><input type="checkbox" className="inline! w-auto! mr-2" defaultChecked={mine?.active??true} name="active"/>Publish store and catalogue</label>
        <button>Save store</button><button type="button" className="link" onClick={()=>configure(false)}>Cancel</button>
      </form>:editor!==null?<form key={editor} onSubmit={submit}>
        <input type="hidden" name="action" value={editor?'edit':'create'}/>
        <input type="hidden" name="id" value={editor}/>
        <label>{business?'Product':'Homegrown fruit or vegetable'}<input name="name" maxLength={100} required defaultValue={item?.name}/></label>
        <label>Description<textarea name="description" maxLength={1000} className="block border rounded w-full p-2" defaultValue={item?.description}/></label>
        <label>Price (₹)<input type="number" name="price" required min="0" step="0.01" defaultValue={item?.price}/></label>
        <label>Per unit<input required name="unit" maxLength={40} placeholder="kg, pot, packet…" defaultValue={item?.unit}/></label>
        <label>{item?.photo?'Replace photo':'Photo'} · up to 5 MB<input name="photo" type="file" accept="image/jpeg,image/png,image/webp"/></label>
        {!business&&<>
          <label>Contact for group buyers<input name="contact" required maxLength={120} defaultValue={item?.contact}/></label>
          <strong>Only selected groups can see this ad</strong>
          {!Object.keys(data.groups).length&&<p>Join a group first. Refresh the marketplace after joining.</p>}
          {Object.entries(data.groups).map(([id,name])=><label key={id}>
            <input type="checkbox" className="inline! w-auto! mr-2" name="groups" value={id} defaultChecked={item?.groups.includes(id)}/>{name}</label>)}
        </>}
        <label><input className="inline! w-auto! mr-2" type="checkbox" name="available" defaultChecked={item?.available??true}/>In stock</label>
        <button>Save listing</button><button type="button" className="link" onClick={()=>edit(null)}>Cancel</button>
      </form>:detail?<article className="single product space-y-4">
        <a href="#market">← Market</a>
        {detail.photo&&<img className="rounded-xl" src={api+detail.id+'/photo/'} alt={detail.name}/>}
        <h2>{detail.name}</h2>
        <p>₹{detail.price} / {detail.unit} · {detail.available?'Available':'Out of stock'}</p>
        <p>{detail.description}</p>
        {detail.seller?<a href={'#market/store/'+detail.seller}>{detail.sellerName} →</a>:<p>{detail.sellerName} · {detail.groups.map(g=>data.groups[g]).join(', ')}</p>}
        <p>Contact · {detail.contact}</p>
        {detail.own&&<div className="flex gap-4">
          <button onClick={()=>edit(detail.id)}>Edit</button>
          <button className="link" onClick={()=>{
            if(!confirm('Delete '+detail.name+'?'))return
            const f=new FormData();f.set('action','delete');f.set('id',String(detail.id));void sync(f)
          }}>Delete</button>
        </div>}
      </article>:<>
        <div className="controls">
        {store?<section className="bg-white rounded-xl p-4">
          <button className="link" onClick={()=>location.hash='market'}>← All stores</button>
          <h2>{store.name}</h2><p>{store.address}</p><p>Contact · {store.contact}</p>
          <a target="_blank" rel="noreferrer" className="underline" href={'https://www.openstreetmap.org/?mlat='+store.lat+'&mlon='+store.lon}>View on OpenStreetMap ↗</a>
        </section>:<select aria-label="Marketplace category" value={filter} onChange={e=>location.hash=e.target.value==="all"?"market":"market/"+e.target.value}>
          <option value="all">All listings</option>
          {!business&&<option value="near">Within my saved radius</option>}
          <option value="shop">Shops</option><option value="nursery">Nurseries</option>
          {!business&&<option value="produce">Group produce</option>}
          <option value="mine">My listings</option>
        </select>}
        <input aria-label="Search catalogue" placeholder="Search products or sellers" value={query} onChange={e=>search(e.target.value)}/>
        <label className="block"><input className="inline! w-auto! mr-2" type="checkbox" checked={stock} onChange={e=>available(e.target.checked)}/>In stock only</label></div>
        {data.locationError&&<p>Nearby distances unavailable. All stores are still searchable.</p>}
        <div className="tiles">
          {!store&&stores.filter(s=>(!stock&&matches(s.name))||products.some(i=>i.seller===s.seller)).map(s=>{
            const image=data.items.find(i=>i.seller===s.seller&&i.photo)
            return <a key={'s'+s.seller} className="tile" href={'#market/store/'+s.seller}>
              <span className="media"><img src={image?api+image.id+'/photo/':cover(s.kind==='shop'?0:26)} alt=""/>
                <b>{s.kind} {s.km!==null?'· '+s.km+' km':''}</b></span>
              <span className="caption"><strong>{s.name}</strong>
                <small>{s.active?data.items.filter(i=>i.seller===s.seller).length+' products':'Hidden'}</small></span>
            </a>})}
          {products.map(i=><a key={i.id} className="tile" href={'#market/item/'+i.id}>
            <span className="media"><img src={i.photo?api+i.id+'/photo/':cover(i.seller?18:2)} alt=""/>
            <b>₹{i.price} / {i.unit}</b></span>
            <span className="caption"><strong>{i.name}</strong><small>{i.sellerName} · {i.available?'Available':'Out of stock'}</small></span>
          </a>)}
        </div>
        {!products.length&&!busy&&<Empty pic={2}>{filter==='near'?'No nearby products. Check your saved area in Nearby.':'No matching products yet.'}</Empty>}
      </>}
    </fieldset>
}
