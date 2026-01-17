//document.getElementById('count').innerText = 5

let countEl = document.getElementById('count-el')

let count = 0



console.log(count)

function increment() {
    count = count + 1
    document.getElementById('count-el').innerText = count
    concolse.log("The button was clicked")
}
function save() {
    console.log(count)
}