const modelURL = "https://teachablemachine.withgoogle.com/models/MIs3jb-c-/";

async function startCamera(button) {
    const camera = document.getElementById("webcam-container");
    const labels = document.getElementById("label-container");
    let webcam;

    button.disabled = true;
    button.textContent = "Loading...";
    labels.textContent = "";

    try {
        const model = await tmImage.load(
            modelURL + "model.json",
            modelURL + "metadata.json"
        );

        webcam = new tmImage.Webcam(300, 300, true);
        await webcam.setup();
        await webcam.play();
        camera.appendChild(webcam.canvas);

        button.textContent = "Camera Started";
        requestAnimationFrame(predict);

        async function predict() {
            try {
                webcam.update();
                const predictions = await model.predict(webcam.canvas);

                // Highest score first
                predictions.sort((a, b) => b.probability - a.probability);

                labels.textContent = predictions.map(prediction => {
                    const percent = (prediction.probability * 100).toFixed(2);
                    return `${prediction.className}: ${percent}%`;
                }).join("\n");

                requestAnimationFrame(predict);
            } catch (error) {
                showError(error);
            }
        }
    } catch (error) {
        showError(error);
    }

    function showError(error) {
        webcam?.stop();
        camera.replaceChildren();
        labels.textContent = `Error: ${error.message}`;
        button.disabled = false;
        button.textContent = "Start Camera";
    }
}