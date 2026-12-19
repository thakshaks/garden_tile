import { createRoot } from 'react-dom/client'
import '@fontsource-variable/dm-sans'
import '@fontsource/lora/700.css'
import './style.css'
import Account from './Account'

createRoot(document.getElementById('root')!).render(<Account/>)
