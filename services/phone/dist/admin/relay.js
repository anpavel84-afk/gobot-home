'use strict';
const form=document.getElementById('relay-form'),result=document.getElementById('result');
form.addEventListener('submit',async event=>{
  event.preventDefault();
  const button=form.querySelector('button'),data=new FormData(form);
  button.disabled=true;result.textContent='Проверяю доступ. Реле переключаться не будет.';
  try{
    const response=await fetch('/api/sophia/admin/relay',{method:'POST',headers:{'Content-Type':'application/json'},
      body:JSON.stringify({client_id:data.get('client_id'),client_secret:data.get('client_secret'),
        device_id:data.get('device_id'),region:data.get('region'),confirm:data.get('confirm')==='on'})});
    const value=await response.json();
    result.textContent=response.ok?'Доступ проверен. Ключ сохранён на PLAN. Состояние реле: '+(value.state==='on'?'включено.':'выключено.'):
      'Подключение не сохранено: '+(typeof value.detail==='string'?value.detail:'ошибка проверки')+'.';
  }catch(error){result.textContent='Результат сохранения неизвестен. Автоматического повтора нет.';}
  finally{form.elements.client_secret.value='';button.disabled=false;}
});
