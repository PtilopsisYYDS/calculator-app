function splitFunction() {
    let str = document.getElementById("fileInput").value;
    let arr = str.split(",").map(Number); // Convert to an array of numbers
    return arr;
}