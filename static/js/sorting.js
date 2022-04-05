const table = document.getElementById('sortableTable');
const headers = document.querySelectorAll('th');

[].forEach.call(headers, function(header, index){
    header.addEventListener('click', function (){
        sortColumn(index);
    })
})

const tableBody = table.querySelector('tbody');
const rows = table.querySelectorAll('tr');

const sortColumn = function (index){
    const newRows = Array.from(rows);
    const direction = directions[index] || 'asc';
    const multiplier = (direction === 'asc') ? 1 : -1;
    newRows.sort(function(rowA, rowB){
        const cellA = rowA.querySelectorAll('td')[index].innerHTML;
        const cellB = rowB.querySelectorAll('td')[index].innerHTML;

        const a = transform(index, cellA);
        const b = transform(index, cellB);

        switch (true){
            case a > b:
                return 1 * multiplier;
            case a < b:
                return -1 * multiplier;
            case a === b:
                return 0;
        }
    });

    [].forEach.call(rows, function (row){
        tableBody.removeChild(row);
    });
    directions[index] = direction === 'asc' ? 'desc' : 'asc';
    newRows.forEach(function (newRow){
        tableBody.appendChild(newRow);
    })

}


const transform = function (index, content){
    const type = headers[index].getAttribute('datatype');
    switch (type){
        case 'number':
            return parseFloat(content);
        case 'string':
        default:
            return content;
    }
}


const directions = Array.from(headers).map(function (header){
    return '';
});
