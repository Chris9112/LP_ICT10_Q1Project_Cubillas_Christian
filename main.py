from pyscript import document

def create_order(event):
    name = document.getElementById("name").value
    address = document.getElementById("address").value
    contact = document.getElementById("contact").value
    order = document.getElementById("order").value

    if not name or not address or not contact:
        output = "Please fill out all details now!!!."
    else:
        output = f"""
         Limbus Café Order Summary 
        ------------------------------
        Customer: {name}
        Address: {address}
        Contact: {contact}
        Order: {order}

        “Every brew brings you closer to the truth or uhmm I don't really know...”
        """

    document.getElementById("output").innerText = output
