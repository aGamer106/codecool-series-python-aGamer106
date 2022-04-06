const shows = document.querySelectorAll("li");


shows.forEach(show => {
    show.addEventListener('click', e => {
        let actor_id = e.target.closest("li").dataset.actor_id;

        fetch(`/actors/${actor_id}`)
        .then(data => data.json())
        .then(chars => {
            const outputBox = document.querySelector(`span[data-show-id="${actor_id}"]`)
            outputBox.innerText = chars.map(c => c.name).join(" ");
          })
    })
})

