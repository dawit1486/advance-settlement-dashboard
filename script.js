// Sample data - in a real app, this would come from an API
const settlementData = [
    { id: 1, name: 'Abdi Kumera Tesso', total: 13500.00, settled: 13500.00, status: 'Settled' },
    { id: 2, name: 'Abdi Yaikob Mulatu', total: 174400.00, settled: 150000.00, status: 'Partially Settled' },
    { id: 3, name: 'Abeba Haile Eshetu', total: 27000.00, settled: 27000.00, status: 'Settled' },
    { id: 4, name: 'Abiy Abebe Tefera', total: 41000.00, settled: 20000.00, status: 'Partially Settled' },
    { id: 5, name: 'Abiy Tibebu Adenew', total: 245652.17, settled: 0, status: 'Unsettled' },
    { id: 6, name: 'Abraham Aregawi G/Hiwot', total: 87010.00, settled: 87010.00, status: 'Settled' },
    { id: 7, name: 'Adisu Gonder Berenda', total: 68000.00, settled: 68000.00, status: 'Settled' },
    { id: 8, name: 'Adisu Mamo Ayana', total: 15750.00, settled: 15750.00, status: 'Settled' },
    { id: 9, name: 'Alemayew Yonas Hordofa', total: 1089177.08, settled: 1000000.00, status: 'Partially Settled' },
    { id: 10, name: 'Amdee Altaye Zike', total: 12589500.00, settled: 12589500.00, status: 'Settled' },
    { id: 11, name: 'Amerti Gemechu Dinagde', total: 2034534.86, settled: 2000000.00, status: 'Partially Settled' },
    { id: 12, name: 'Amir Sultan Bedewi', total: 27000.00, settled: 27000.00, status: 'Settled' },
    { id: 13, name: 'Ashebir Abera Abebe', total: 109060.01, settled: 100000.00, status: 'Partially Settled' },
    { id: 14, name: 'Ayana Alemu Tesema', total: 10500.00, settled: 0, status: 'Unsettled' },
    { id: 15, name: 'Ayansa Kebede Kitila', total: 68800.00, settled: 68800.00, status: 'Settled' },
    { id: 16, name: 'Ayantu Kefale Marine', total: 584022.04, settled: 500000.00, status: 'Partially Settled' },
    { id: 17, name: 'Bacha Adamu Etefa', total: 2434230.36, settled: 2434230.36, status: 'Settled' },
    { id: 18, name: 'Bethlehem Fufa Urgessa', total: 19374836.59, settled: 19000000.00, status: 'Partially Settled' },
    { id: 19, name: 'Bikila Kumera Tolasa', total: 21248.44, settled: 20000.00, status: 'Partially Settled' },
    { id: 20, name: 'Biruk Worku Challa', total: 88053.00, settled: 88053.00, status: 'Settled' }
];

// Format currency
const formatCurrency = (amount) => {
    return new Intl.NumberFormat('en-ET', {
        style: 'decimal',
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    }).format(amount) + ' ETB';
};

// Calculate summary
const calculateSummary = (data) => {
    const totalAmount = data.reduce((sum, item) => sum + item.total, 0);
    const totalSettled = data.reduce((sum, item) => sum + item.settled, 0);
    const totalUnsettled = totalAmount - totalSettled;
    const totalPurchasers = data.length;
    
    return {
        totalAmount,
        totalSettled,
        totalUnsettled,
        totalPurchasers
    };
};

// Update summary cards
const updateSummaryCards = (summary) => {
    document.getElementById('total-amount').textContent = formatCurrency(summary.totalAmount);
    document.getElementById('total-settled').textContent = formatCurrency(summary.totalSettled);
    document.getElementById('total-unsettled').textContent = formatCurrency(summary.totalUnsettled);
    document.getElementById('total-purchasers').textContent = summary.totalPurchasers;
};

// Create table row
const createTableRow = (item) => {
    const row = document.createElement('tr');
    const unsettled = item.total - item.settled;
    const settledPercentage = (item.settled / item.total * 100).toFixed(1);
    
    row.innerHTML = `
        <td>${item.id}</td>
        <td>${item.name}</td>
        <td class="text-right">${formatCurrency(item.total)}</td>
        <td class="text-right">${formatCurrency(item.settled)}</td>
        <td class="text-right">${formatCurrency(unsettled)}</td>
        <td class="text-center ${settledPercentage === '100.0' ? 'text-success' : 'text-danger'}">
            ${settledPercentage}%
        </td>
    `;
    
    return row;
};

// Render table
const renderTable = (data) => {
    const tbody = document.getElementById('data-table-body');
    tbody.innerHTML = '';
    
    if (data.length === 0) {
        const row = document.createElement('tr');
        row.innerHTML = '<td colspan="6" class="text-center">No data found</td>';
        tbody.appendChild(row);
        return;
    }
    
    data.forEach(item => {
        tbody.appendChild(createTableRow(item));
    });
};

// Filter data based on search input
const filterData = (searchTerm) => {
    if (!searchTerm) return settlementData;
    
    const term = searchTerm.toLowerCase();
    return settlementData.filter(item => 
        item.name.toLowerCase().includes(term)
    );
};

// Initialize the dashboard
const initDashboard = () => {
    const searchInput = document.getElementById('search-input');
    
    // Initial render
    const summary = calculateSummary(settlementData);
    updateSummaryCards(summary);
    renderTable(settlementData);
    
    // Add search functionality
    searchInput.addEventListener('input', (e) => {
        const filteredData = filterData(e.target.value);
        const filteredSummary = calculateSummary(filteredData);
        
        updateSummaryCards(filteredSummary);
        renderTable(filteredData);
    });
};

// Wait for DOM to load
document.addEventListener('DOMContentLoaded', initDashboard);
