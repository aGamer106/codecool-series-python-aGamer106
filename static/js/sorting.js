const table = document.getElementById("sortableTable");
const headers = table.querySelectorAll("th");

const tableBody = table.querySelector("tbody");
const rows = tableBody.querySelectorAll("tr");

headers.forEach((header, index) => {
    header.addEventListener("click", () => {
        sortColumn(index);
    });
});

let currentDirection = "asc";
const directions = ["asc", "desc"];

const sortColumn = function (index) {
    currentDirection = directions[(directions.indexOf(currentDirection) + 1) % 2];

    [...rows]
        .sort(function (rowA, rowB) {
            const cellA = rowA.querySelector(`td:nth-of-type(${index + 1})`);
            const cellB = rowB.querySelector(`td:nth-of-type(${index + 1})`);

            if (currentDirection === "asc") {
                return transform(index, cellA.innerText) >
                    transform(index, cellB.innerText)
                    ? 1
                    : -1;
            } else {
                return transform(index, cellA.innerText) >
                    transform(index, cellB.innerText)
                    ? -1
                    : 1;
            }
        })
        .forEach((rows) => {
            tableBody.appendChild(rows);
        });
};

const transform = function (index, content) {
                switch (headers[index].getAttribute("datatype")) {
                    case "number":
                        return parseFloat(content);
                    case "string":
                    default:
                        return content;
                }
            };