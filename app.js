// World Development Indicators Dashboard JavaScript

// Data Storage
let wdiData = [];
let historicalData = [];
let indicators = [];
let currentCharts = {};

// Initialize the application
document.addEventListener('DOMContentLoaded', function() {
    console.log('DOM loaded, initializing app...');
    initializeData();
    initializeNavigation();
    initializeOverviewTab();
    initializeDataExplorer();
    initializeCountryComparison();
    initializePredictiveModels();
    initializeReportGenerator();
});

// Data Initialization
function initializeData() {
    // Sample World Development Indicators data
    wdiData = [
        {"country": "United States", "year": 2020, "gdp_per_capita": 63416, "life_expectancy": 78.86, "population": 331002651, "unemployment": 8.1, "co2_emissions": 14.24, "internet_users": 87.27},
        {"country": "China", "year": 2020, "gdp_per_capita": 10500, "life_expectancy": 77.47, "population": 1439323776, "unemployment": 4.2, "co2_emissions": 7.41, "internet_users": 64.99},
        {"country": "Germany", "year": 2020, "gdp_per_capita": 45733, "life_expectancy": 81.33, "population": 83783942, "unemployment": 3.8, "co2_emissions": 7.69, "internet_users": 89.65},
        {"country": "India", "year": 2020, "gdp_per_capita": 1947, "life_expectancy": 69.42, "population": 1380004385, "unemployment": 5.4, "co2_emissions": 1.91, "internet_users": 45.0},
        {"country": "Brazil", "year": 2020, "gdp_per_capita": 6797, "life_expectancy": 75.88, "population": 212559417, "unemployment": 13.3, "co2_emissions": 2.25, "internet_users": 74.86},
        {"country": "United Kingdom", "year": 2020, "gdp_per_capita": 40285, "life_expectancy": 81.32, "population": 67886011, "unemployment": 4.5, "co2_emissions": 5.55, "internet_users": 94.9},
        {"country": "Japan", "year": 2020, "gdp_per_capita": 39285, "life_expectancy": 84.62, "population": 125836021, "unemployment": 2.8, "co2_emissions": 8.52, "internet_users": 83.0},
        {"country": "Canada", "year": 2020, "gdp_per_capita": 43241, "life_expectancy": 82.43, "population": 37742154, "unemployment": 9.5, "co2_emissions": 14.25, "internet_users": 91.71},
        {"country": "France", "year": 2020, "gdp_per_capita": 38625, "life_expectancy": 82.67, "population": 65273511, "unemployment": 8.0, "co2_emissions": 4.27, "internet_users": 85.55},
        {"country": "Australia", "year": 2020, "gdp_per_capita": 51812, "life_expectancy": 83.44, "population": 25499884, "unemployment": 6.5, "co2_emissions": 15.37, "internet_users": 88.24},
        {"country": "South Korea", "year": 2020, "gdp_per_capita": 31846, "life_expectancy": 83.03, "population": 51269185, "unemployment": 4.0, "co2_emissions": 11.58, "internet_users": 96.02},
        {"country": "Mexico", "year": 2020, "gdp_per_capita": 8347, "life_expectancy": 75.05, "population": 128932753, "unemployment": 4.4, "co2_emissions": 3.72, "internet_users": 70.1},
        {"country": "Russia", "year": 2020, "gdp_per_capita": 10126, "life_expectancy": 72.58, "population": 145934462, "unemployment": 5.8, "co2_emissions": 11.45, "internet_users": 85.0},
        {"country": "South Africa", "year": 2020, "gdp_per_capita": 5090, "life_expectancy": 64.13, "population": 59308690, "unemployment": 28.7, "co2_emissions": 6.95, "internet_users": 68.2},
        {"country": "Nigeria", "year": 2020, "gdp_per_capita": 2097, "life_expectancy": 54.69, "population": 206139589, "unemployment": 9.0, "co2_emissions": 0.49, "internet_users": 51.4}
    ];

    historicalData = [
        {"country": "United States", "year": 2015, "gdp_per_capita": 56762, "life_expectancy": 78.69},
        {"country": "United States", "year": 2016, "gdp_per_capita": 57638, "life_expectancy": 78.54},
        {"country": "United States", "year": 2017, "gdp_per_capita": 59928, "life_expectancy": 78.54},
        {"country": "United States", "year": 2018, "gdp_per_capita": 62869, "life_expectancy": 78.87},
        {"country": "United States", "year": 2019, "gdp_per_capita": 65281, "life_expectancy": 78.87},
        {"country": "China", "year": 2015, "gdp_per_capita": 8069, "life_expectancy": 76.96},
        {"country": "China", "year": 2016, "gdp_per_capita": 8117, "life_expectancy": 77.06},
        {"country": "China", "year": 2017, "gdp_per_capita": 8827, "life_expectancy": 77.15},
        {"country": "China", "year": 2018, "gdp_per_capita": 9771, "life_expectancy": 77.25},
        {"country": "China", "year": 2019, "gdp_per_capita": 10262, "life_expectancy": 77.35}
    ];

    indicators = [
        {"code": "NY.GDP.PCAP.CD", "name": "GDP per capita (current US$)", "category": "Economy"},
        {"code": "SP.DYN.LE00.IN", "name": "Life expectancy at birth, total (years)", "category": "Health"},
        {"code": "SP.POP.TOTL", "name": "Population, total", "category": "Demographics"},
        {"code": "SL.UEM.TOTL.ZS", "name": "Unemployment, total (% of total labor force)", "category": "Economy"},
        {"code": "EN.ATM.CO2E.PC", "name": "CO2 emissions (metric tons per capita)", "category": "Environment"},
        {"code": "IT.NET.USER.ZS", "name": "Internet users (% of population)", "category": "Technology"}
    ];
    
    console.log('Data initialized successfully');
}

// Navigation System
function initializeNavigation() {
    console.log('Initializing navigation...');
    
    const navTabs = document.querySelectorAll('.nav-tab');
    const tabContents = document.querySelectorAll('.tab-content');
    
    console.log('Found nav tabs:', navTabs.length);
    console.log('Found tab contents:', tabContents.length);

    navTabs.forEach((tab, index) => {
        console.log(`Setting up tab ${index}:`, tab.getAttribute('data-tab'));
        
        tab.addEventListener('click', function(e) {
            e.preventDefault();
            console.log('Tab clicked:', this.getAttribute('data-tab'));
            
            const tabId = this.getAttribute('data-tab');
            
            // Remove active class from all tabs and contents
            navTabs.forEach(t => {
                t.classList.remove('active');
                console.log('Removed active from tab:', t.getAttribute('data-tab'));
            });
            
            tabContents.forEach(content => {
                content.classList.remove('active');
                console.log('Removed active from content:', content.id);
            });
            
            // Add active class to clicked tab and corresponding content
            this.classList.add('active');
            const targetContent = document.getElementById(tabId);
            if (targetContent) {
                targetContent.classList.add('active');
                console.log('Activated tab:', tabId);
            } else {
                console.error('Could not find content for tab:', tabId);
            }
        });
    });
    
    console.log('Navigation initialized successfully');
}

// Overview Tab Implementation
function initializeOverviewTab() {
    console.log('Initializing overview tab...');
    
    updateGlobalStats();
    
    // Wait a bit for DOM to be fully ready
    setTimeout(() => {
        createOverviewChart();
        
        // Add event listener for indicator selection
        const indicatorSelect = document.getElementById('overview-indicator');
        if (indicatorSelect) {
            console.log('Adding change listener to indicator select');
            indicatorSelect.addEventListener('change', function() {
                console.log('Indicator changed to:', this.value);
                updateOverviewChart(this.value);
            });
        } else {
            console.error('Could not find overview-indicator select element');
        }
    }, 100);
}

function updateGlobalStats() {
    console.log('Updating global stats...');
    
    // Calculate global statistics
    const avgGDP = wdiData.reduce((sum, d) => sum + d.gdp_per_capita, 0) / wdiData.length;
    const avgLife = wdiData.reduce((sum, d) => sum + d.life_expectancy, 0) / wdiData.length;
    const totalPop = wdiData.reduce((sum, d) => sum + d.population, 0) / 1e9; // Convert to billions
    const avgInternet = wdiData.reduce((sum, d) => sum + d.internet_users, 0) / wdiData.length;

    const avgGdpEl = document.getElementById('avg-gdp');
    const avgLifeEl = document.getElementById('avg-life');
    const totalPopEl = document.getElementById('total-pop');
    const avgInternetEl = document.getElementById('avg-internet');
    
    if (avgGdpEl) avgGdpEl.textContent = '$' + Math.round(avgGDP).toLocaleString();
    if (avgLifeEl) avgLifeEl.textContent = avgLife.toFixed(1);
    if (totalPopEl) totalPopEl.textContent = totalPop.toFixed(1);
    if (avgInternetEl) avgInternetEl.textContent = avgInternet.toFixed(1) + '%';
    
    console.log('Global stats updated');
}

function createOverviewChart() {
    console.log('Creating overview chart...');
    
    const canvas = document.getElementById('overviewChart');
    if (!canvas) {
        console.error('Could not find overviewChart canvas');
        return;
    }
    
    const ctx = canvas.getContext('2d');
    
    currentCharts.overview = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: wdiData.map(d => d.country),
            datasets: [{
                label: 'GDP per capita (USD)',
                data: wdiData.map(d => d.gdp_per_capita),
                backgroundColor: ['#1FB8CD', '#FFC185', '#B4413C', '#ECEBD5', '#5D878F', '#DB4545', '#D2BA4C', '#964325', '#944454', '#13343B', '#1FB8CD', '#FFC185', '#B4413C', '#ECEBD5', '#5D878F'],
                borderColor: '#1FB8CD',
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                title: {
                    display: true,
                    text: 'GDP per capita by Country (2020)'
                },
                legend: {
                    display: false
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        callback: function(value) {
                            return '$' + value.toLocaleString();
                        }
                    }
                },
                x: {
                    ticks: {
                        maxRotation: 45
                    }
                }
            }
        }
    });
    
    console.log('Overview chart created successfully');
}

function updateOverviewChart(indicator) {
    console.log('Updating overview chart for indicator:', indicator);
    
    if (!currentCharts.overview) {
        console.error('Overview chart not found');
        return;
    }
    
    const indicatorLabels = {
        'gdp_per_capita': 'GDP per capita (USD)',
        'life_expectancy': 'Life expectancy (years)',
        'unemployment': 'Unemployment rate (%)',
        'co2_emissions': 'CO2 emissions (metric tons per capita)',
        'internet_users': 'Internet users (% of population)'
    };

    const data = wdiData.map(d => d[indicator]);
    
    currentCharts.overview.data.datasets[0].label = indicatorLabels[indicator];
    currentCharts.overview.data.datasets[0].data = data;
    
    // Update chart title
    currentCharts.overview.options.plugins.title.text = indicatorLabels[indicator] + ' by Country (2020)';
    
    // Update y-axis formatter
    const isPercentage = indicator === 'unemployment' || indicator === 'internet_users';
    const isCurrency = indicator === 'gdp_per_capita';
    
    currentCharts.overview.options.scales.y.ticks.callback = function(value) {
        if (isCurrency) return '$' + value.toLocaleString();
        if (isPercentage) return value + '%';
        return value.toFixed(1);
    };
    
    currentCharts.overview.update();
    console.log('Overview chart updated');
}

// Data Explorer Implementation
function initializeDataExplorer() {
    console.log('Initializing data explorer...');
    
    setTimeout(() => {
        populateCountryFilter();
        populateDataTable();
        createCorrelationChart();
        createScatterChart();
        
        // Add event listener for country filter
        const countryFilter = document.getElementById('country-filter');
        if (countryFilter) {
            countryFilter.addEventListener('change', function() {
                console.log('Country filter changed to:', this.value);
                populateDataTable(this.value);
            });
        }
    }, 200);
}

function populateCountryFilter() {
    const select = document.getElementById('country-filter');
    if (!select) {
        console.error('Could not find country-filter select');
        return;
    }
    
    const countries = [...new Set(wdiData.map(d => d.country))].sort();
    
    countries.forEach(country => {
        const option = document.createElement('option');
        option.value = country;
        option.textContent = country;
        select.appendChild(option);
    });
    
    console.log('Country filter populated with', countries.length, 'countries');
}

function populateDataTable(filterCountry = '') {
    const tbody = document.getElementById('dataTableBody');
    if (!tbody) {
        console.error('Could not find dataTableBody');
        return;
    }
    
    tbody.innerHTML = '';
    
    const filteredData = filterCountry ? 
        wdiData.filter(d => d.country === filterCountry) : 
        wdiData;
    
    filteredData.forEach(row => {
        const tr = document.createElement('tr');
        tr.innerHTML = `
            <td>${row.country}</td>
            <td>$${row.gdp_per_capita.toLocaleString()}</td>
            <td>${row.life_expectancy.toFixed(1)}</td>
            <td>${row.population.toLocaleString()}</td>
            <td>${row.unemployment.toFixed(1)}%</td>
            <td>${row.co2_emissions.toFixed(2)}</td>
            <td>${row.internet_users.toFixed(1)}%</td>
        `;
        tbody.appendChild(tr);
    });
    
    console.log('Data table populated with', filteredData.length, 'rows');
}

function createCorrelationChart() {
    const canvas = document.getElementById('correlationChart');
    if (!canvas) {
        console.error('Could not find correlationChart canvas');
        return;
    }
    
    const ctx = canvas.getContext('2d');
    
    // Calculate correlation matrix
    const variables = ['gdp_per_capita', 'life_expectancy', 'unemployment', 'co2_emissions', 'internet_users'];
    const correlations = calculateCorrelationMatrix(variables);
    
    currentCharts.correlation = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: ['GDP-Life Exp', 'GDP-Unemployment', 'GDP-CO2', 'GDP-Internet', 'Life-Internet'],
            datasets: [{
                label: 'Correlation Coefficient',
                data: [
                    correlations['gdp_per_capita']['life_expectancy'],
                    correlations['gdp_per_capita']['unemployment'],
                    correlations['gdp_per_capita']['co2_emissions'],
                    correlations['gdp_per_capita']['internet_users'],
                    correlations['life_expectancy']['internet_users']
                ],
                backgroundColor: function(context) {
                    const value = context.parsed.y;
                    return value > 0 ? '#1FB8CD' : '#B4413C';
                },
                borderColor: '#13343B',
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                title: {
                    display: true,
                    text: 'Key Variable Correlations'
                }
            },
            scales: {
                y: {
                    min: -1,
                    max: 1,
                    ticks: {
                        callback: function(value) {
                            return value.toFixed(2);
                        }
                    }
                }
            }
        }
    });
    
    console.log('Correlation chart created');
}

function createScatterChart() {
    const canvas = document.getElementById('scatterChart');
    if (!canvas) {
        console.error('Could not find scatterChart canvas');
        return;
    }
    
    const ctx = canvas.getContext('2d');
    
    currentCharts.scatter = new Chart(ctx, {
        type: 'scatter',
        data: {
            datasets: [{
                label: 'Countries',
                data: wdiData.map(d => ({
                    x: d.gdp_per_capita,
                    y: d.life_expectancy,
                    country: d.country
                })),
                backgroundColor: '#1FB8CD',
                borderColor: '#13343B',
                pointRadius: 6,
                pointHoverRadius: 8
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                title: {
                    display: true,
                    text: 'GDP per Capita vs Life Expectancy'
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            const point = context.raw;
                            return `${point.country}: GDP $${point.x.toLocaleString()}, Life Exp ${point.y.toFixed(1)} years`;
                        }
                    }
                }
            },
            scales: {
                x: {
                    title: {
                        display: true,
                        text: 'GDP per capita (USD)'
                    },
                    ticks: {
                        callback: function(value) {
                            return '$' + value.toLocaleString();
                        }
                    }
                },
                y: {
                    title: {
                        display: true,
                        text: 'Life expectancy (years)'
                    }
                }
            }
        }
    });
    
    console.log('Scatter chart created');
}

// Country Comparison Implementation
function initializeCountryComparison() {
    console.log('Initializing country comparison...');
    
    setTimeout(() => {
        populateCountryCheckboxes();
        createComparisonChart();
        createTimeSeriesChart();
    }, 300);
}

function populateCountryCheckboxes() {
    const container = document.getElementById('countryCheckboxes');
    if (!container) {
        console.error('Could not find countryCheckboxes container');
        return;
    }
    
    const countries = [...new Set(wdiData.map(d => d.country))].sort();
    
    countries.forEach(country => {
        const label = document.createElement('label');
        const checkbox = document.createElement('input');
        checkbox.type = 'checkbox';
        checkbox.value = country;
        checkbox.addEventListener('change', updateComparisonCharts);
        
        label.appendChild(checkbox);
        label.appendChild(document.createTextNode(' ' + country));
        container.appendChild(label);
    });
    
    // Select first 3 countries by default
    const checkboxes = container.querySelectorAll('input[type="checkbox"]');
    for (let i = 0; i < Math.min(3, checkboxes.length); i++) {
        checkboxes[i].checked = true;
    }
    
    setTimeout(() => {
        updateComparisonCharts();
    }, 100);
    
    console.log('Country checkboxes populated');
}

function updateComparisonCharts() {
    const selectedCountries = getSelectedCountries();
    console.log('Updating comparison charts for countries:', selectedCountries);
    updateComparisonChart(selectedCountries);
    updateTimeSeriesChart(selectedCountries);
}

function getSelectedCountries() {
    const checkboxes = document.querySelectorAll('#countryCheckboxes input[type="checkbox"]:checked');
    return Array.from(checkboxes).map(cb => cb.value);
}

function createComparisonChart() {
    const canvas = document.getElementById('comparisonChart');
    if (!canvas) {
        console.error('Could not find comparisonChart canvas');
        return;
    }
    
    const ctx = canvas.getContext('2d');
    
    currentCharts.comparison = new Chart(ctx, {
        type: 'radar',
        data: {
            labels: ['GDP per capita', 'Life expectancy', 'Internet users', 'CO2 emissions', 'Low unemployment'],
            datasets: []
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                title: {
                    display: true,
                    text: 'Multi-Indicator Country Comparison (Normalized)'
                }
            },
            scales: {
                r: {
                    beginAtZero: true,
                    max: 1
                }
            }
        }
    });
    
    console.log('Comparison chart created');
}

function updateComparisonChart(selectedCountries) {
    if (!currentCharts.comparison || selectedCountries.length === 0) return;
    
    const colors = ['#1FB8CD', '#FFC185', '#B4413C', '#ECEBD5', '#5D878F'];
    const datasets = [];
    
    selectedCountries.forEach((country, index) => {
        const countryData = wdiData.find(d => d.country === country);
        if (!countryData) return;
        
        // Normalize data to 0-1 scale for radar chart
        const normalized = normalizeCountryData(countryData);
        
        datasets.push({
            label: country,
            data: [
                normalized.gdp_per_capita,
                normalized.life_expectancy,
                normalized.internet_users,
                normalized.co2_emissions,
                normalized.unemployment_inverse // Lower unemployment is better
            ],
            backgroundColor: colors[index % colors.length] + '40',
            borderColor: colors[index % colors.length],
            borderWidth: 2,
            pointRadius: 4
        });
    });
    
    currentCharts.comparison.data.datasets = datasets;
    currentCharts.comparison.update();
    
    console.log('Comparison chart updated');
}

function createTimeSeriesChart() {
    const canvas = document.getElementById('timeSeriesChart');
    if (!canvas) {
        console.error('Could not find timeSeriesChart canvas');
        return;
    }
    
    const ctx = canvas.getContext('2d');
    
    currentCharts.timeSeries = new Chart(ctx, {
        type: 'line',
        data: {
            labels: [2015, 2016, 2017, 2018, 2019, 2020],
            datasets: []
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                title: {
                    display: true,
                    text: 'GDP per Capita Over Time'
                }
            },
            scales: {
                y: {
                    title: {
                        display: true,
                        text: 'GDP per capita (USD)'
                    },
                    ticks: {
                        callback: function(value) {
                            return '$' + value.toLocaleString();
                        }
                    }
                }
            }
        }
    });
    
    console.log('Time series chart created');
}

function updateTimeSeriesChart(selectedCountries) {
    if (!currentCharts.timeSeries || selectedCountries.length === 0) return;
    
    const colors = ['#1FB8CD', '#FFC185', '#B4413C', '#ECEBD5', '#5D878F'];
    const datasets = [];
    const years = [2015, 2016, 2017, 2018, 2019, 2020];
    
    selectedCountries.forEach((country, index) => {
        const timeSeriesData = years.map(year => {
            if (year === 2020) {
                const countryData = wdiData.find(d => d.country === country);
                return countryData ? countryData.gdp_per_capita : null;
            } else {
                const historicalPoint = historicalData.find(d => d.country === country && d.year === year);
                return historicalPoint ? historicalPoint.gdp_per_capita : null;
            }
        });
        
        datasets.push({
            label: country,
            data: timeSeriesData,
            borderColor: colors[index % colors.length],
            backgroundColor: colors[index % colors.length] + '20',
            borderWidth: 3,
            pointRadius: 5,
            tension: 0.1
        });
    });
    
    currentCharts.timeSeries.data.datasets = datasets;
    currentCharts.timeSeries.update();
    
    console.log('Time series chart updated');
}

// Predictive Models Implementation
function initializePredictiveModels() {
    console.log('Initializing predictive models...');
    
    setTimeout(() => {
        const runModelBtn = document.getElementById('runModel');
        const makePredictionBtn = document.getElementById('makePrediction');
        
        if (runModelBtn) {
            runModelBtn.addEventListener('click', runPredictiveModel);
        }
        
        if (makePredictionBtn) {
            makePredictionBtn.addEventListener('click', makePrediction);
        }
        
        createModelChart();
    }, 400);
}

function createModelChart() {
    const canvas = document.getElementById('modelChart');
    if (!canvas) {
        console.error('Could not find modelChart canvas');
        return;
    }
    
    const ctx = canvas.getContext('2d');
    
    currentCharts.model = new Chart(ctx, {
        type: 'scatter',
        data: {
            datasets: []
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                title: {
                    display: true,
                    text: 'Predictive Model Visualization'
                }
            },
            scales: {
                x: {
                    title: {
                        display: true,
                        text: 'Predictor Variable'
                    }
                },
                y: {
                    title: {
                        display: true,
                        text: 'Target Variable'
                    }
                }
            }
        }
    });
    
    console.log('Model chart created');
}

let currentModel = null;

function runPredictiveModel() {
    console.log('Running predictive model...');
    showLoadingIndicator();
    
    setTimeout(() => {
        const predictorVar = document.getElementById('predictor-var').value;
        const targetVar = document.getElementById('target-var').value;
        
        if (predictorVar === targetVar) {
            hideLoadingIndicator();
            alert('Please select different variables for predictor and target.');
            return;
        }
        
        // Prepare data
        const xData = wdiData.map(d => d[predictorVar]).filter(v => v !== null && v !== undefined);
        const yData = wdiData.map(d => d[targetVar]).filter(v => v !== null && v !== undefined);
        
        // Calculate linear regression
        currentModel = calculateLinearRegression(xData, yData);
        
        // Update model metrics
        const r2El = document.getElementById('r2Score');
        const rmseEl = document.getElementById('rmseScore');
        
        if (r2El) r2El.textContent = currentModel.r2.toFixed(3);
        if (rmseEl) rmseEl.textContent = currentModel.rmse.toFixed(2);
        
        // Update chart
        updateModelChart(predictorVar, targetVar, xData, yData, currentModel);
        
        hideLoadingIndicator();
        console.log('Model completed successfully');
    }, 1000);
}

function updateModelChart(predictorVar, targetVar, xData, yData, model) {
    if (!currentCharts.model) return;
    
    // Create scatter plot data
    const scatterData = xData.map((x, i) => ({ x: x, y: yData[i] }));
    
    // Create regression line data
    const minX = Math.min(...xData);
    const maxX = Math.max(...xData);
    const regressionLine = [
        { x: minX, y: model.slope * minX + model.intercept },
        { x: maxX, y: model.slope * maxX + model.intercept }
    ];
    
    currentCharts.model.data.datasets = [
        {
            label: 'Data Points',
            data: scatterData,
            backgroundColor: '#1FB8CD',
            borderColor: '#13343B',
            pointRadius: 6
        },
        {
            label: 'Regression Line',
            data: regressionLine,
            type: 'line',
            backgroundColor: '#B4413C',
            borderColor: '#B4413C',
            borderWidth: 3,
            pointRadius: 0,
            tension: 0
        }
    ];
    
    // Update axis labels
    const variableLabels = {
        'gdp_per_capita': 'GDP per capita (USD)',
        'life_expectancy': 'Life expectancy (years)',
        'unemployment': 'Unemployment rate (%)',
        'co2_emissions': 'CO2 emissions (metric tons per capita)',
        'internet_users': 'Internet users (% of population)'
    };
    
    currentCharts.model.options.scales.x.title.text = variableLabels[predictorVar];
    currentCharts.model.options.scales.y.title.text = variableLabels[targetVar];
    currentCharts.model.options.plugins.title.text = `${variableLabels[targetVar]} vs ${variableLabels[predictorVar]}`;
    
    currentCharts.model.update();
}

function makePrediction() {
    if (!currentModel) {
        alert('Please run a model first.');
        return;
    }
    
    const inputValue = parseFloat(document.getElementById('prediction-input').value);
    if (isNaN(inputValue)) {
        alert('Please enter a valid number.');
        return;
    }
    
    const prediction = currentModel.slope * inputValue + currentModel.intercept;
    
    const resultDiv = document.getElementById('predictionResult');
    const targetVar = document.getElementById('target-var').value;
    const variableLabels = {
        'gdp_per_capita': 'GDP per capita',
        'life_expectancy': 'life expectancy',
        'unemployment': 'unemployment rate',
        'co2_emissions': 'CO2 emissions',
        'internet_users': 'internet users percentage'
    };
    
    if (resultDiv) {
        resultDiv.innerHTML = `Predicted ${variableLabels[targetVar]}: <strong>${prediction.toFixed(2)}</strong>`;
        resultDiv.style.display = 'block';
    }
}

// Report Generator Implementation
function initializeReportGenerator() {
    console.log('Initializing report generator...');
    
    setTimeout(() => {
        const generateBtn = document.getElementById('generateReport');
        const downloadBtn = document.getElementById('downloadReport');
        
        if (generateBtn) {
            generateBtn.addEventListener('click', generateReport);
        }
        
        if (downloadBtn) {
            downloadBtn.addEventListener('click', downloadReport);
        }
    }, 500);
}

function generateReport() {
    console.log('Generating report...');
    showLoadingIndicator();
    
    setTimeout(() => {
        const includeOverview = document.getElementById('include-overview').checked;
        const includeCorrelation = document.getElementById('include-correlation').checked;
        const includeComparison = document.getElementById('include-comparison').checked;
        const includeModel = document.getElementById('include-model').checked;
        
        let report = 'WORLD DEVELOPMENT INDICATORS ANALYSIS REPORT\n';
        report += '=' .repeat(50) + '\n\n';
        report += `Generated on: ${new Date().toLocaleString()}\n\n`;
        
        if (includeOverview) {
            report += 'GLOBAL OVERVIEW\n';
            report += '-'.repeat(20) + '\n';
            
            const avgGDP = wdiData.reduce((sum, d) => sum + d.gdp_per_capita, 0) / wdiData.length;
            const avgLife = wdiData.reduce((sum, d) => sum + d.life_expectancy, 0) / wdiData.length;
            const totalPop = wdiData.reduce((sum, d) => sum + d.population, 0);
            const avgInternet = wdiData.reduce((sum, d) => sum + d.internet_users, 0) / wdiData.length;
            
            report += `Average GDP per capita: $${Math.round(avgGDP).toLocaleString()}\n`;
            report += `Average life expectancy: ${avgLife.toFixed(1)} years\n`;
            report += `Total population: ${(totalPop / 1e9).toFixed(2)} billion\n`;
            report += `Average internet penetration: ${avgInternet.toFixed(1)}%\n\n`;
        }
        
        if (includeCorrelation) {
            report += 'CORRELATION ANALYSIS\n';
            report += '-'.repeat(20) + '\n';
            
            const variables = ['gdp_per_capita', 'life_expectancy', 'unemployment', 'co2_emissions', 'internet_users'];
            const correlations = calculateCorrelationMatrix(variables);
            
            report += `GDP per capita & Life expectancy: ${correlations['gdp_per_capita']['life_expectancy'].toFixed(3)}\n`;
            report += `GDP per capita & Internet users: ${correlations['gdp_per_capita']['internet_users'].toFixed(3)}\n`;
            report += `Life expectancy & Internet users: ${correlations['life_expectancy']['internet_users'].toFixed(3)}\n\n`;
        }
        
        if (includeComparison) {
            report += 'COUNTRY COMPARISON\n';
            report += '-'.repeat(20) + '\n';
            
            const selectedCountries = getSelectedCountries();
            if (selectedCountries.length > 0) {
                selectedCountries.forEach(country => {
                    const data = wdiData.find(d => d.country === country);
                    if (data) {
                        report += `${country}:\n`;
                        report += `  GDP per capita: $${data.gdp_per_capita.toLocaleString()}\n`;
                        report += `  Life expectancy: ${data.life_expectancy.toFixed(1)} years\n`;
                        report += `  Internet users: ${data.internet_users.toFixed(1)}%\n\n`;
                    }
                });
            } else {
                report += 'No countries selected for comparison.\n\n';
            }
        }
        
        if (includeModel && currentModel) {
            report += 'PREDICTIVE MODEL RESULTS\n';
            report += '-'.repeat(25) + '\n';
            
            const predictorVar = document.getElementById('predictor-var').value;
            const targetVar = document.getElementById('target-var').value;
            
            report += `Model: ${targetVar} ~ ${predictorVar}\n`;
            report += `R² Score: ${currentModel.r2.toFixed(3)}\n`;
            report += `RMSE: ${currentModel.rmse.toFixed(2)}\n`;
            report += `Equation: y = ${currentModel.slope.toFixed(3)}x + ${currentModel.intercept.toFixed(3)}\n\n`;
        }
        
        report += 'END OF REPORT\n';
        
        const reportContentEl = document.getElementById('reportContent');
        if (reportContentEl) {
            reportContentEl.textContent = report;
        }
        
        hideLoadingIndicator();
        console.log('Report generated successfully');
    }, 500);
}

function downloadReport() {
    const reportContent = document.getElementById('reportContent').textContent;
    
    if (!reportContent || reportContent.includes('Click "Generate Report"')) {
        alert('Please generate a report first.');
        return;
    }
    
    const blob = new Blob([reportContent], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'wdi_analysis_report.txt';
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
}

// Utility Functions
function calculateCorrelationMatrix(variables) {
    const correlations = {};
    
    variables.forEach(var1 => {
        correlations[var1] = {};
        variables.forEach(var2 => {
            if (var1 === var2) {
                correlations[var1][var2] = 1;
            } else {
                const data1 = wdiData.map(d => d[var1]);
                const data2 = wdiData.map(d => d[var2]);
                correlations[var1][var2] = calculateCorrelation(data1, data2);
            }
        });
    });
    
    return correlations;
}

function calculateCorrelation(x, y) {
    const n = x.length;
    const sumX = x.reduce((a, b) => a + b, 0);
    const sumY = y.reduce((a, b) => a + b, 0);
    const sumXY = x.reduce((sum, xi, i) => sum + xi * y[i], 0);
    const sumX2 = x.reduce((sum, xi) => sum + xi * xi, 0);
    const sumY2 = y.reduce((sum, yi) => sum + yi * yi, 0);
    
    const numerator = n * sumXY - sumX * sumY;
    const denominator = Math.sqrt((n * sumX2 - sumX * sumX) * (n * sumY2 - sumY * sumY));
    
    return denominator === 0 ? 0 : numerator / denominator;
}

function calculateLinearRegression(x, y) {
    const n = x.length;
    const sumX = x.reduce((a, b) => a + b, 0);
    const sumY = y.reduce((a, b) => a + b, 0);
    const sumXY = x.reduce((sum, xi, i) => sum + xi * y[i], 0);
    const sumX2 = x.reduce((sum, xi) => sum + xi * xi, 0);
    
    const slope = (n * sumXY - sumX * sumY) / (n * sumX2 - sumX * sumX);
    const intercept = (sumY - slope * sumX) / n;
    
    // Calculate R² and RMSE
    const yMean = sumY / n;
    let ssRes = 0;
    let ssTot = 0;
    
    for (let i = 0; i < n; i++) {
        const yPred = slope * x[i] + intercept;
        ssRes += Math.pow(y[i] - yPred, 2);
        ssTot += Math.pow(y[i] - yMean, 2);
    }
    
    const r2 = 1 - (ssRes / ssTot);
    const rmse = Math.sqrt(ssRes / n);
    
    return { slope, intercept, r2, rmse };
}

function normalizeCountryData(countryData) {
    // Get min/max values for normalization
    const gdpValues = wdiData.map(d => d.gdp_per_capita);
    const lifeValues = wdiData.map(d => d.life_expectancy);
    const internetValues = wdiData.map(d => d.internet_users);
    const co2Values = wdiData.map(d => d.co2_emissions);
    const unemploymentValues = wdiData.map(d => d.unemployment);
    
    return {
        gdp_per_capita: (countryData.gdp_per_capita - Math.min(...gdpValues)) / (Math.max(...gdpValues) - Math.min(...gdpValues)),
        life_expectancy: (countryData.life_expectancy - Math.min(...lifeValues)) / (Math.max(...lifeValues) - Math.min(...lifeValues)),
        internet_users: (countryData.internet_users - Math.min(...internetValues)) / (Math.max(...internetValues) - Math.min(...internetValues)),
        co2_emissions: (countryData.co2_emissions - Math.min(...co2Values)) / (Math.max(...co2Values) - Math.min(...co2Values)),
        unemployment_inverse: 1 - ((countryData.unemployment - Math.min(...unemploymentValues)) / (Math.max(...unemploymentValues) - Math.min(...unemploymentValues)))
    };
}

function showLoadingIndicator() {
    const indicator = document.getElementById('loadingIndicator');
    if (indicator) {
        indicator.classList.remove('hidden');
    }
}

function hideLoadingIndicator() {
    const indicator = document.getElementById('loadingIndicator');
    if (indicator) {
        indicator.classList.add('hidden');
    }
}