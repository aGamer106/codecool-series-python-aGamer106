

document.querySelectorAll('ol li').forEach(li =>{
    li.addEventListener('click', getActors)
    }
)

async function getActors(e){
    e.preventDefault();
    let year = e.target.id;
    console.log(year);
    const request = await fetch('/comedies-from-year/' + year);
    if (request.ok){
        const result = await request.json()
        document.querySelector('ul').innerHTML = result.map(actor => `<li>${actor.name}</li>`).join('');
        console.log(result);
    }
    // console.log(request);
}