// const ulTag = document.querySelector('ul');
// let allPages = 20;
//
// function element(allPages, page){
//     let liTag = '';
//     let currentLi;
//     let previousPages = page - 1;
//     let nextPages = page + 1;
//     if(page > 1){
//         liTag += `<li class="page-item onclick='element(allPages, ${page - 1})' "><a class="page-link" tabindex="-1"> << </a></li>`
//     }
//
//     if(page > 2){
//         liTag += `<li class="page-item"><a class="page-link"></a></li>`
//     }
//
//     for (let pageLength = previousPages; pageLength <= nextPages; pageLength++){
//         if (page === pageLength){
//             currentLi = 'active';
//         }
//         else{
//             currentLi = "";
//         }
//         liTag += `<li class="page-item ${currentLi}"><a class="page-link">${pageLength}</a></li>`;
//     }
//
//     if(page < allPages){
//         liTag += `<li class="page-item onclick='element(allPages, ${page + 1}' "><a class="page-link"> >> </a></li>`;
//     }
//     ulTag.innerHTML = liTag;
// }
// element(20, 5)


// let tbody = document.querySelector('tbody');
// let tr = tbody.getElementsByTagName('tr');
// let select = document.querySelector('select');
// let ul = document.querySelector('.pagination');
//
// let arrayTr = [];
// for(let i = 0; i<=tr.length; i++)
// {
//     arrayTr.push(tr[i]);
// }
//
// select.onchange = rowCount;
//
// function rowCount(e){
//     let neil = ul.querySelectorAll('.list');
//     neil.forEach(n=>n.remove());
//     let limit = parseInt(e.target.value);
//     displayPage(limit)
// }
//
// function displayPage(limit){
//     tbody.innerHTML = '';
//     for (let i = 0; i <= limit; i++){
//         tbody.appendChild(arrayTr[i]);
//     }
// }
// displayPage(5);
//
// function buttonGenerator(limit){
//     const nofTr = arrayTr.length;
//     if (nofTr <= limit){
//         ul.style.display = 'none';
//     }
//     else{
//         ul.style.display = 'flex';
//         const nofPage = Math.ceil(nofTr/limit);
//
//         for(i=1; i<=nofPage; i++){
//             let li = document.createElement('li');
//             li.className = 'list';
//             let a = document.createElement('a');
//             a.href = '#';
//             a.setAttribute('data-page', i);
//             li.appendChild(a);
//             a.innerText = i;
//             ul.insertBefore(li, ul.querySelector('.next'));
//
//             a.onclick = e => {
//                 let x = e.target.getAttribute('data-page');
//                 tbody.innerHTML = '';
//                 x--;
//                 let start = limit * x;
//                 let end = start + limit;
//                 let page = arrayTr.slice(start, e);
//
//                 for (let i=0; i<page.length; i++){
//                     let item = page[i];
//                     tbody.appendChild(item)
//                 }
//             }
//         }
//     }
// }