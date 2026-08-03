const $=id=>document.getElementById(id);
const titles={dashboard:'대시보드',form:'신고 등록',list:'신고 내역',company:'회사 정보'};
let reports=[];

function toast(msg){const t=$('toast');t.textContent=msg;t.classList.add('show');setTimeout(()=>t.classList.remove('show'),1800)}
function badge(s){const c=s==='완료'?'done':s==='전송 대기'?'pending':'draft';return `<span class="badge ${c}">${s}</span>`}

function go(page){
 document.querySelectorAll('.page').forEach(x=>x.classList.remove('active'));
 document.querySelectorAll('.nav').forEach(x=>x.classList.remove('active'));
 $(page).classList.add('active');document.querySelector(`[data-page="${page}"]`)?.classList.add('active');$('pageTitle').textContent=titles[page];
 if(page==='dashboard')loadDashboard();if(page==='list')loadReports();if(page==='company')loadCompany();
}
document.querySelectorAll('.nav').forEach(b=>b.onclick=()=>go(b.dataset.page));
$('quickAdd').onclick=()=>{resetForm();go('form')};

function resetForm(){
 $('reportForm').reset();$('reportId').value='';$('reportDate').value=new Date().toISOString().slice(0,10);$('formTitle').textContent='신고 등록';
}
$('resetForm').onclick=resetForm;resetForm();

async function api(url,options={}){
 const res=await fetch(url,{headers:{'Content-Type':'application/json',...(options.headers||{})},...options});
 if(!res.ok){let m='요청 처리 중 오류가 발생했습니다.';try{m=(await res.json()).detail||m}catch{}throw new Error(m)}
 if(res.status===204)return null;return res.json();
}

$('reportForm').onsubmit=async e=>{
 e.preventDefault();
 const body={
  agency:$('agency').value,report_type:$('reportType').value,report_date:$('reportDate').value,status:$('status').value,
  item_name:$('itemName').value.trim(),variety_name:$('varietyName').value.trim(),quantity:Number($('quantity').value),unit:$('unit').value,
  location:$('location').value.trim(),lot_no:$('lotNo').value.trim(),customer:$('customer').value.trim(),manager:$('manager').value.trim(),memo:$('memo').value.trim()
 };
 try{
  const id=$('reportId').value;
  await api(id?`/api/reports/${id}`:'/api/reports',{method:id?'PUT':'POST',body:JSON.stringify(body)});
  toast(id?'수정했습니다.':'저장했습니다.');resetForm();go('list');
 }catch(err){alert(err.message)}
};

async function loadReports(){
 const p=new URLSearchParams({search:$('search').value,agency:$('filterAgency').value,report_type:$('filterType').value,status:$('filterStatus').value});
 reports=await api('/api/reports?'+p.toString());$('listCount').textContent=`총 ${reports.length}건`;
 $('reportRows').innerHTML=reports.length?reports.map(r=>`<tr><td>${r.report_date}</td><td>${r.agency}</td><td>${r.report_type}</td><td>${r.item_name}</td><td>${r.variety_name}</td><td>${r.quantity.toLocaleString()} ${r.unit}</td><td>${r.customer||'-'}</td><td>${badge(r.status)}</td><td><button class="btn edit" onclick="editReport(${r.id})">수정</button> <button class="btn danger" onclick="deleteReport(${r.id})">삭제</button></td></tr>`).join(''):'<tr><td colspan="9" class="empty">등록된 신고가 없습니다.</td></tr>';
}
['search','filterAgency','filterType','filterStatus'].forEach(id=>$(id).addEventListener(id==='search'?'input':'change',loadReports));

async function editReport(id){
 const r=await api(`/api/reports/${id}`);
 const map={reportId:r.id,agency:r.agency,reportType:r.report_type,reportDate:r.report_date,status:r.status,itemName:r.item_name,varietyName:r.variety_name,quantity:r.quantity,unit:r.unit,location:r.location,lotNo:r.lot_no,customer:r.customer,manager:r.manager,memo:r.memo};
 Object.entries(map).forEach(([k,v])=>$(k).value=v??'');$('formTitle').textContent='신고 수정';go('form');
}
async function deleteReport(id){if(!confirm('삭제할까요?'))return;await api(`/api/reports/${id}`,{method:'DELETE'});toast('삭제했습니다.');loadReports();loadDashboard()}

async function loadDashboard(){
 const d=await api('/api/dashboard');$('statTotal').textContent=d.total;$('statDraft').textContent=d.draft;$('statPending').textContent=d.pending;$('statDone').textContent=d.done;
 const list=await api('/api/reports');$('recentRows').innerHTML=list.length?list.slice(0,5).map(r=>`<tr><td>${r.report_date}</td><td>${r.agency}</td><td>${r.report_type}</td><td>${r.item_name} / ${r.variety_name}</td><td>${r.quantity.toLocaleString()} ${r.unit}</td><td>${badge(r.status)}</td></tr>`).join(''):'<tr><td colspan="6" class="empty">등록된 신고가 없습니다.</td></tr>';
}

async function loadCompany(){
 const c=await api('/api/company');$('companyName').value=c.company_name;$('businessNo').value=c.business_no;$('ceoName').value=c.ceo_name;$('address').value=c.address;$('phone').value=c.phone;
}
$('companyForm').onsubmit=async e=>{e.preventDefault();await api('/api/company',{method:'PUT',body:JSON.stringify({company_name:$('companyName').value,business_no:$('businessNo').value,ceo_name:$('ceoName').value,address:$('address').value,phone:$('phone').value})});toast('회사정보를 저장했습니다.')};

loadDashboard();
