// Backend API URL
const API_URL = "http://127.0.0.1:8000";

// Get JWT token
const token = localStorage.getItem("access_token");

// Check authentication
if (!token) {
    window.location.href = "login.html";
}

// Authorization headers
function getAuthHeaders() {
    return {
        "Authorization": `Bearer ${token}`
    };
}


// Load data when page opens
document.addEventListener("DOMContentLoaded", () => {
    loadTransactions();
    loadSummary();

    document.getElementById("transaction-date").value =
        new Date().toISOString().split("T")[0];
});


// Get all transactions
async function loadTransactions() {
    try {
        const response = await fetch(`${API_URL}/transactions/`, {
            headers: getAuthHeaders()
        });

        if (response.status === 401) {
            localStorage.removeItem("access_token");
            window.location.href = "login.html";
            return;
        }

        if (!response.ok) throw new Error("Failed to load transactions");

        const transactions = await response.json();

        const table = document.getElementById("transaction-list");
        table.innerHTML = "";

        transactions.forEach(transaction => {
            const row = document.createElement("tr");

            row.innerHTML = `
                <td>${transaction.transaction_id}</td>
                <td>₹${Number(transaction.amount).toFixed(2)}</td>
                <td>${transaction.transaction_type}</td>
                <td>${transaction.category_name ?? "-"}</td>
                <td>${transaction.describe || "-"}</td>
                <td>${transaction.transaction_date}</td>
                <td>
                    <button onclick="editTransaction(${transaction.transaction_id})">
                        Edit
                    </button>
                    <button onclick="deleteTransaction(${transaction.transaction_id})">
                        Delete
                    </button>
                </td>
            `;

            table.appendChild(row);
        });

    } catch (error) {
        console.error("Error loading transactions:", error);
    }
}


// Get income and expense summary
async function loadSummary() {
    try {
        const response = await fetch(`${API_URL}/transactions/summary`, {
            headers: getAuthHeaders()
        });

        if (!response.ok) throw new Error("Failed to load summary");

        const data = await response.json();

        document.getElementById("total-income").textContent =
            `₹${Number(data.total_income).toFixed(2)}`;

        document.getElementById("total-expenses").textContent =
            `₹${Number(data.total_expenses).toFixed(2)}`;

        document.getElementById("balance").textContent =
            `₹${Number(data.balance).toFixed(2)}`;

    } catch (error) {
        console.error("Error loading summary:", error);
    }
}


// Add transaction
document.getElementById("transaction-form").addEventListener("submit", async function(event) {
    event.preventDefault();

    const transaction = {
        amount: Number(document.getElementById("amount").value),
        transaction_type: document.getElementById("transaction-type").value,
        category_id: Number(document.getElementById("category").value),
        describe: document.getElementById("description").value,
        transaction_date: document.getElementById("transaction-date").value
    };

    try {
        const response = await fetch(`${API_URL}/transactions/`, {
            method: "POST",
            headers: {
                ...getAuthHeaders(),
                "Content-Type": "application/json"
            },
            body: JSON.stringify(transaction)
        });

        const result = await response.json();

        if (!response.ok) {
            alert(result.detail || "Could not add transaction");
            return;
        }

        alert("Transaction added successfully!");

        this.reset();

        document.getElementById("transaction-date").value =
            new Date().toISOString().split("T")[0];

        await loadTransactions();
        await loadSummary();

    } catch (error) {
        console.error("Error adding transaction:", error);
        alert("Unable to connect to backend");
    }
});


// Delete transaction
async function deleteTransaction(id) {
    if (!confirm("Are you sure you want to delete this transaction?")) {
        return;
    }

    try {
        const response = await fetch(`${API_URL}/transactions/${id}`, {
            method: "DELETE",
            headers: getAuthHeaders()
        });

        const result = await response.json();

        if (!response.ok) {
            alert(result.detail || "Could not delete transaction");
            return;
        }

        alert("Transaction deleted successfully!");

        await loadTransactions();
        await loadSummary();

    } catch (error) {
        console.error("Error deleting transaction:", error);
        alert("Unable to connect to backend");
    }
}


// Edit transaction
async function editTransaction(id) {
    try {
        const response = await fetch(`${API_URL}/transactions/`, {
            headers: getAuthHeaders()
        });

        if (!response.ok) {
            throw new Error("Failed to load transaction");
        }

        const transactions = await response.json();

        const transaction = transactions.find(
            item => item.transaction_id === id
        );

        if (!transaction) {
            alert("Transaction not found");
            return;
        }

        document.getElementById("edit-id").value = transaction.transaction_id;
        document.getElementById("edit-amount").value = transaction.amount;
        document.getElementById("edit-type").value = transaction.transaction_type;
        document.getElementById("edit-category").value = transaction.category_id;
        document.getElementById("edit-description").value = transaction.describe || "";
        document.getElementById("edit-date").value = transaction.transaction_date;

        document.getElementById("edit-section").style.display = "block";

        document.getElementById("edit-section").scrollIntoView({
            behavior: "smooth"
        });

    } catch (error) {
        console.error("Error loading transaction:", error);
        alert("Unable to load transaction");
    }
}


// Update transaction
document.getElementById("edit-form").addEventListener("submit", async function(event) {
    event.preventDefault();

    const id = document.getElementById("edit-id").value;

    const updatedTransaction = {
        amount: Number(document.getElementById("edit-amount").value),
        transaction_type: document.getElementById("edit-type").value,
        category_id: Number(document.getElementById("edit-category").value),
        describe: document.getElementById("edit-description").value,
        transaction_date: document.getElementById("edit-date").value
    };

    try {
        const response = await fetch(`${API_URL}/transactions/${id}`, {
            method: "PUT",
            headers: {
                ...getAuthHeaders(),
                "Content-Type": "application/json"
            },
            body: JSON.stringify(updatedTransaction)
        });

        const result = await response.json();

        if (!response.ok) {
            alert(result.detail || "Update failed");
            return;
        }

        alert("Transaction updated successfully!");

        document.getElementById("edit-section").style.display = "none";

        await loadTransactions();
        await loadSummary();

    } catch (error) {
        console.error("Error updating transaction:", error);
        alert("Unable to connect to backend");
    }
});


// Cancel editing
document.getElementById("cancel-edit").addEventListener("click", function() {
    document.getElementById("edit-section").style.display = "none";
    document.getElementById("edit-form").reset();
});

// Logout functionality
document.getElementById("logout-btn").addEventListener("click", function () {

    localStorage.removeItem("access_token");

    alert("Logged out successfully!");

    window.location.href = "login.html";

});
