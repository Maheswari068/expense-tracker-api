
const API_URL = "http://127.0.0.1:8000";


// Get today's date in YYYY-MM format
function getCurrentMonth() {
    const today = new Date();

    const year = today.getFullYear();
    const month = String(today.getMonth() + 1).padStart(2, "0");

    return `${year}-${month}`;
}


// Load categories from REST API
async function loadCategories() {
    try {
        const response = await fetch(`${API_URL}/categories/`);

        if (!response.ok) {
            throw new Error("Could not load categories");
        }

        const categories = await response.json();

        const addDropdown = document.getElementById("category");
        const filterDropdown = document.getElementById("category-filter");

        categories.forEach(category => {
            const addOption = document.createElement("option");
            addOption.value = category.id;
            addOption.textContent = category.name;
            addDropdown.appendChild(addOption);

            const filterOption = document.createElement("option");
            filterOption.value = category.id;
            filterOption.textContent = category.name;
            filterDropdown.appendChild(filterOption);
        });

    } catch (error) {
        console.error("Category error:", error);
        alert("Unable to load categories. Check whether FastAPI is running.");
    }
}


// Load expenses using REST API
async function loadExpenses() {
    try {
        const params = new URLSearchParams();

        const categoryId = document.getElementById("category-filter").value;
        const fromDate = document.getElementById("from-date").value;
        const toDate = document.getElementById("to-date").value;

        if (categoryId) {
            params.append("category_id", categoryId);
        }

        if (fromDate) {
            params.append("from_date", fromDate);
        }

        if (toDate) {
            params.append("to_date", toDate);
        }

        const url = params.toString()
            ? `${API_URL}/expenses/?${params}`
            : `${API_URL}/expenses/`;

        const response = await fetch(url);

        if (!response.ok) {
            throw new Error("Could not load expenses");
        }

        const expenses = await response.json();

        const expenseList = document.getElementById("expense-list");
        const expenseCount = document.getElementById("expense-count");

        expenseList.innerHTML = "";

        expenseCount.textContent = `Total records: ${expenses.length}`;

        if (expenses.length === 0) {
            expenseList.innerHTML = `
                <tr>
                    <td colspan="5">No expenses found.</td>
                </tr>
            `;
            return;
        }

        expenses.forEach(expense => {
            const row = document.createElement("tr");

            const values = [
                expense.id,
                expense.description,
                `₹${Number(expense.amount).toFixed(2)}`,
                expense.spent_on,
                expense.category.name
            ];

            values.forEach(value => {
                const cell = document.createElement("td");
                cell.textContent = value;
                row.appendChild(cell);
            });

            expenseList.appendChild(row);
        });

    } catch (error) {
        console.error("Expense error:", error);

        document.getElementById("expense-list").innerHTML = `
            <tr>
                <td colspan="5">Unable to load expenses.</td>
            </tr>
        `;
    }
}


// Load monthly total using REST summary API
async function loadMonthlySummary() {
    const selectedMonth = document.getElementById("summary-month").value;

    if (!selectedMonth) {
        return;
    }

    try {
        const response = await fetch(
            `${API_URL}/summary?month=${selectedMonth}`
        );

        if (!response.ok) {
            throw new Error("Could not load monthly summary");
        }

        const summary = await response.json();

        // Support common total field names
        const total =
            summary.total ??
            summary.total_spend ??
            summary.total_expense ??
            summary.monthly_total ??
            0;

        document.getElementById("monthly-total").textContent =
            Number(total).toFixed(2);

    } catch (error) {
        console.error("Summary error:", error);

        document.getElementById("monthly-total").textContent = "Unavailable";
    }
}


// Load category-wise breakdown using GraphQL
async function loadGraphQLBreakdown() {
    const selectedMonth = document.getElementById("summary-month").value;

    const query = `
        query {
            categories {
                id
                name
                expenses {
                    amount
                    spentOn
                }
            }
        }
    `;

    try {
        const response = await fetch(`${API_URL}/graphql`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ query })
        });

        const result = await response.json();

        if (!response.ok || result.errors) {
            throw new Error(
                result.errors?.[0]?.message || "GraphQL request failed"
            );
        }

        const categories = result.data.categories;

        let total = 0;

        // Calculate each category's spending for the selected month
        const breakdown = categories.map(category => {

            const categoryTotal = category.expenses
                .filter(expense => expense.spentOn.startsWith(selectedMonth))
                .reduce((sum, expense) => sum + Number(expense.amount), 0);

            total += categoryTotal;

            return {
                name: category.name,
                amount: categoryTotal
            };
        });

        const container = document.getElementById("category-breakdown");
        container.innerHTML = "";

        const categoriesWithExpenses = breakdown.filter(
            category => category.amount > 0
        );

        if (categoriesWithExpenses.length === 0) {
            container.textContent = "No expenses for this month.";
            return;
        }

        categoriesWithExpenses.forEach(category => {

            const percentage = total > 0
                ? (category.amount / total) * 100
                : 0;

            const item = document.createElement("div");
            item.className = "breakdown-item";

            const name = document.createElement("span");
            name.textContent = category.name;

            const amount = document.createElement("span");
            amount.textContent =
                `₹${category.amount.toFixed(2)} (${percentage.toFixed(1)}%)`;

            item.appendChild(name);
            item.appendChild(amount);

            container.appendChild(item);
        });

    } catch (error) {
        console.error("GraphQL error:", error);

        document.getElementById("category-breakdown").textContent =
            "Unable to load category breakdown.";
    }
}


// Add expense using REST POST API
document.getElementById("expense-form").addEventListener("submit", async function(event) {

    event.preventDefault();

    const expense = {
        description: document.getElementById("description").value,
        amount: Number(document.getElementById("amount").value),
        spent_on: document.getElementById("spent-on").value,
        category_id: Number(document.getElementById("category").value)
    };

    const message = document.getElementById("form-message");

    try {
        const response = await fetch(`${API_URL}/expenses/`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(expense)
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || "Failed to add expense");
        }

        message.textContent = "Expense added successfully!";
        message.style.color = "green";

        document.getElementById("expense-form").reset();

        // Refresh the expense table and monthly summary
        await loadExpenses();
        await loadMonthlySummary();
        await loadGraphQLBreakdown();

    } catch (error) {
        message.textContent = error.message;
        message.style.color = "red";
    }
});


// Apply expense filters
document.getElementById("filter-button").addEventListener("click", function() {

    const fromDate = document.getElementById("from-date").value;
    const toDate = document.getElementById("to-date").value;

    if (fromDate && toDate && fromDate > toDate) {
        alert("From Date cannot be later than To Date.");
        return;
    }

    loadExpenses();
});


// Reset filters
document.getElementById("reset-button").addEventListener("click", function() {

    document.getElementById("category-filter").value = "";
    document.getElementById("from-date").value = "";
    document.getElementById("to-date").value = "";

    loadExpenses();
});


// Refresh summary when selected month changes
document.getElementById("summary-month").addEventListener("change", function() {
    loadMonthlySummary();
    loadGraphQLBreakdown();
});


// Initial page loading
async function initializePage() {

    document.getElementById("summary-month").value = getCurrentMonth();

    await loadCategories();
    await loadExpenses();
    await loadMonthlySummary();
    await loadGraphQLBreakdown();
}

initializePage();
