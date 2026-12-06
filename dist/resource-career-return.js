// Preserve the learning path only when this resource was opened from a career.
(() => {
  const params=new URLSearchParams(location.search);
  const id=params.get('careerRole');
  if(!id||!/^(?:n\d{3}(?:-[123])?|r\d{2}-\d|m\d{2})$/.test(id))return;
  const main=document.querySelector('main.detail');if(!main)return;
  const title=(params.get('careerTitle')||'岗位').slice(0,80);
  const back=document.createElement('a');back.className='back career-learning-return';
  back.href='careers.html#role='+encodeURIComponent(id);
  back.textContent='← 返回'+title+'的学习路径';
  back.style.display='block';back.style.margin='12px 0 20px';
  main.insertBefore(back,main.querySelector('.detail-hero'));
})();
