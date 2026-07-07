<?php
// Prevent browser caching during demonstration
header("Cache-Control: no-cache, must-revalidate");

/**
 * Step 3: The final function receives the string and prints it raw.
 * * @param string $data
 */
function printData(string $data) {
    // This outputs the data exactly as it was received
    // ruleid: AIK_echoed-request
    echo "Output from function 3: " . $data;
}

/**
 * Step 2: Receives the string and passes it down the chain.
 * * @param string $middleStr
 */
function passDataToFinal(string $middleStr) {
    // Forwarding the parameter to the third function
    printData($middleStr);
}

/**
 * Step 1: Receives the initial input and passes it to the next function.
 * * @param string $initialStr
 */
function receiveInput(string $initialStr) {
    // Forwarding the parameter to the second function
    passDataToFinal($initialStr);
}

// --- Main Code Execution ---

// Check if the 'id' parameter exists in the URL query string
if (isset($_GET['id'])) {
    // Grab the raw input from the superglobal $_GET array
    $userInput = $_GET['id'];

    // Start the chain reaction
    receiveInput($userInput);
} else {
    echo "Please provide an 'id' parameter in the URL. <br>";
    echo "Example: <code>?id=Hello&nbsp;World</code>";
}
?>