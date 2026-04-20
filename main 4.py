from js import document


def run_simulation(event=None):
    try:
        value = int(document.getElementById("num").value)
        # Sample simulation logic
        result = value * value  # square calculation
        status = "SUCCESS" if result % 2 == 0 else "ODD RESULT"
        document.getElementById("output").innerText = (
            f"Input: {value} | Result: {result} | Status: {status}"
        )
    except Exception as e:
        document.getElementById("output").innerText = f"Error: {str(e)}"
