'use strict';
(()=>{
 const body=document.getElementById('article-body');
 if(!body)return;
 const editable=target=>target instanceof Element&&!!target.closest('input,textarea,[contenteditable="true"]');
 const selectionInside=()=>{const selection=window.getSelection();return !!selection&&[selection.anchorNode,selection.focusNode].some(node=>node&&body.contains(node));};
 body.addEventListener('selectstart',event=>{if(!editable(event.target))event.preventDefault();});
 body.addEventListener('contextmenu',event=>{if(!editable(event.target))event.preventDefault();});
 document.addEventListener('copy',event=>{if(selectionInside()&&!editable(event.target))event.preventDefault();});
})();
