document.querySelectorAll('ul li').forEach(li => {
    li.addEventListener('click', getShows)
})

async function getShows(e){
    e.preventDefault();
    let year = e.target.dataset.year;
    const request = await fetch('/shows-from-year/' + year);
    if (request.ok){
        const response = await request.json();
        document.querySelector('ol').innerHTML = response.map(l => `<li>${l.title}</li>`).join("");
    }
}