const form = document.getElementById("giftForm")
const giftsContainer = document.getElementById("gifts");

async function reloadCheckboxes() {
    const checkboxes = document.querySelectorAll(".check")

    checkboxes.forEach(checkbox => {
        checkbox.addEventListener("change", async (event) => {
        const check_bool = form.elements.check.checked;
        const check_id = form.elements.check.id;

        await fetch('/checked', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ check_bool, check_id })
        });
        })
    })
}

async function loadGifts() {
    const response = await fetch('/gifts');
    const gifts = await response.json();
    
    giftsContainer.innerHTML = '';
    gifts.forEach(gift => {
        const item = document.createElement("p");
        const checkbox = document.createElement("input");
        checkbox.type = "checkbox";
        checkbox.className = "check";
        checkbox.id = gift.id
        checkbox.checked = gift.checked;

        item.textContent = `Gift for ${gift.name}: ${gift.gift}`;
        
        giftsContainer.appendChild(item);
        giftsContainer.appendChild(checkbox);

    });
    reloadCheckboxes();
}



form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const name = form.elements.name.value;
    const gift = form.elements.gift.value;

    await fetch('/gifts', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ name, gift })
    });

    form.reset();
    await loadGifts(); 
});

loadGifts();