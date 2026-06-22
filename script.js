document.getElementById("analyzeBtn")
.addEventListener("click", function () {

    let itchy =
        document.getElementById("itchy").value;

    let painful =
        document.getElementById("painful").value;

    let swelling =
        document.getElementById("swelling").value;

    let spreading =
        document.getElementById("spreading").value;

    let bleeding =
        document.getElementById("bleeding").value;

    let duration =
        document.getElementById("duration").value;

    fetch(
        `http://127.0.0.1:8000/recommend?itchy=${itchy}&painful=${painful}&swelling=${swelling}&spreading=${spreading}&bleeding=${bleeding}&duration=${duration}`
    )
    .then(response => response.json())
    .then(data => {

        document.getElementById("result")
        .innerText =
        "Score: " + data.score +
        "\nRecommended Specialist: " +
        data.recommendation;

    });

});

document.getElementById("skinImage")
.addEventListener("change", function(event) {

    let file = event.target.files[0];

    if (file)
    {
        let imageURL = URL.createObjectURL(file);

        let preview =
            document.getElementById("preview");

        preview.src = imageURL;
        preview.style.display = "block";
    }
}); 
