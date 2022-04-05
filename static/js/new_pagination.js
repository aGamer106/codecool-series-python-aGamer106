function doNotReload(page){
    let buttonsDiv = document.querySelector('#paginate');

    fetch(`api/example/${page}`).then(result => result.json()).then(data => {
        console.log(data);
        buttonsDiv.innerHTML = `<button id="previous"> << </button>
                    <button id="1"> 1 </button>
                    <button id="2"> 2 </button>
                    <button id="3"> 3 </button>
                    <button id="4"> 4 </button>
                    <button id="5"> 5 </button>
                    <button id="next"> >> </button>`;
        fillBody(data.data);
        if(page === 1){
        document.getElementById('previous').setAttribute('disabled', "disabled");
        }
        else {
        document.getElementById('previous').removeAttribute('disabled');
        document.getElementById('previous').addEventListener('click', event =>
            doNotReload(page - 1));
        }
        if(page === 66){
        document.getElementById('next').setAttribute('disabled', "disabled");
        }
        else {
        document.getElementById('next').removeAttribute('disabled');
        document.getElementById('next').addEventListener('click', event =>
            doNotReload(page + 1));
        }
        if(page === 2 || page === 1){
            document.getElementById('1').addEventListener('click', event => doNotReload(1));
            document.getElementById('2').addEventListener('click', event => doNotReload(2));
            document.getElementById('3').addEventListener('click', event => doNotReload(3));
            document.getElementById('4').addEventListener('click', event => doNotReload(4));
            document.getElementById('5').addEventListener('click', event => doNotReload(5));
            document.getElementById('1').innerHTML = "1";
            document.getElementById('2').innerHTML = '2';
            document.getElementById('3').innerHTML = '3';
            document.getElementById('4').innerHTML = '4';
            document.getElementById('5').innerHTML = '5';
            if (page === 1) {
                document.getElementById(`1`).style.backgroundColor = 'red';

            }
            else {
                document.getElementById(`2`).style.backgroundColor = 'red';

            }

        }
        else if (page === 65 || page === 66){
            document.getElementById('1').addEventListener('click', event => doNotReload(62));
            document.getElementById('2').addEventListener('click', event => doNotReload(63));
            document.getElementById('3').addEventListener('click', event => doNotReload(64));
            document.getElementById('4').addEventListener('click', event => doNotReload(65));
            document.getElementById('5').addEventListener('click', event => doNotReload(66));
            document.getElementById('1').innerHTML = "62";
            document.getElementById('2').innerHTML = '63';
            document.getElementById('3').innerHTML = '64';
            document.getElementById('4').innerHTML = '65';
            document.getElementById('5').innerHTML = '66';
            if (page === 65) {
                document.getElementById(`4`).style.backgroundColor = 'red';

            }
            else
            {
                document.getElementById(`5`).style.backgroundColor = 'red';
            }

        }

        else
        {
            document.getElementById('1').addEventListener('click', event => doNotReload(page-2));
            document.getElementById('2').addEventListener('click', event => doNotReload(page-1));
            document.getElementById('3').addEventListener('click', event => doNotReload(page));
            document.getElementById('4').addEventListener('click', event => doNotReload(page+1));
            document.getElementById('5').addEventListener('click', event => doNotReload(page+2));
            document.getElementById('3').style.backgroundColor = 'red';
            document.getElementById('1').innerHTML = `${page-2}`;
            document.getElementById('2').innerHTML = `${page-1}`;
            document.getElementById('3').innerHTML = `${page}`;
            document.getElementById('4').innerHTML = `${page+1}`;
            document.getElementById('5').innerHTML = `${page+2}`;
        }
    })

}

function fillBody(shows){
    document.querySelector('#tbody').innerHTML = '';
    for(let show of shows){
        let row = `
        <tr>
            <td><a href="/show/${show.id}">${show.id}</a></td>
            <td>${ show.title }</td>
            <td>${ show.year }</td>
            <td>${ show.runtime }</td>
            <td>${ show.rating }</td>
            <td>${ show.genres }</td>`
        if (!!show.trailer){
            row += `<td><a href="${show.trailer}" > Link </a></td>`;
        }
        else{
            row += `<td>No URL</td>`;
        }
        if (!!show.homepage){
            row += `<td><a href="${show.homepage}">Homepage</a></td></tr>`;
        }
        else{
            row += `<td>No URL</td></tr>`;
        }
        document.querySelector('#tbody').innerHTML += row;
    }
}




doNotReload(1);
// doNotReload(2);
// doNotReload(3);
// doNotReload(4);
// doNotReload(5);
