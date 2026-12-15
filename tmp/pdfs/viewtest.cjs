const fs=require('fs'),vm=require('vm'),assert=require('assert')
const html=fs.readFileSync('compare.html','utf8')
const opts=Array.from(html.matchAll(/<option value="(\d+)">/g),m=>m[1]).filter(n=>n!=='0')
const b={},document={getElementById(id){return b[id]??=( {value:100,options:id==='chapter'?opts.map(value=>({value})):[],add(v){this.options.push(v)},replaceChildren(...xs){this.children=xs},append(x){this.children.push(x)}})},querySelectorAll(){return []}}
const context={window:{},document,location:{hash:''},Option:class{constructor(t,value){this.value=value}},Image:class{style={}}}
vm.createContext(context)
vm.runInContext(html.split('<script>')[1].split('</script>')[0],context)
const all=new Set()
function check(){
 for(const el of [...b.left.children,...b.right.children]){assert(fs.existsSync(el.src),el.src);all.add(el.src)}
}
for(let j=1;j<=415;++j){context.go(j);check();assert.equal(b.num.value,j)}
for(const chapter of opts){b.chapter.onchange({target:{value:chapter}});check();assert.equal(b.chapter.value,chapter)}
for(let j=1;j<=25;++j){b.fig.onchange({target:{value:String(j)}});check();assert(b.r.textContent.endsWith('Fig. '+j))}
assert.equal(all.size,806)
console.log('offline viewer',all.size,'images',opts.length,'sections',b.fig.options.length,'figures')
