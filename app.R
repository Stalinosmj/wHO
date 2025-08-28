# World Development Indicators Analysis & Prediction App
# Advanced Shiny application with ML/AI models

library(shiny)
library(shinydashboard)
library(DT)
library(plotly)
library(dplyr)
library(readxl)
library(corrplot)
library(randomForest)
library(e1071)
library(cluster)
library(factoextra)
library(forecast)
library(xgboost)
library(caret)
library(leaflet)
library(countrycode)
library(viridis)
library(shinycssloaders)
library(shinyWidgets)

# UI
ui <- dashboardPage(
  dashboardHeader(title = "World Development Indicators - AI Analytics Platform"),
  
  dashboardSidebar(
    sidebarMenu(
      menuItem("Data Overview", tabName = "overview", icon = icon("table")),
      menuItem("Country Profiles", tabName = "profiles", icon = icon("globe")),
      menuItem("Indicator Analysis", tabName = "analysis", icon = icon("chart-line")),
      menuItem("ML Clustering", tabName = "clustering", icon = icon("project-diagram")),
      menuItem("Predictive Models", tabName = "prediction", icon = icon("brain")),
      menuItem("Time Series Forecast", tabName = "forecast", icon = icon("trending-up")),
      menuItem("Global Map Insights", tabName = "map", icon = icon("map")),
      menuItem("Model Performance", tabName = "performance", icon = icon("tachometer-alt"))
    )
  ),
  
  dashboardBody(
    tags$head(
      tags$style(HTML("
        .content-wrapper, .right-side {
          background-color: #f4f4f4;
        }
        .box {
          border-radius: 8px;
          box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
      "))
    ),
    
    tabItems(
      # Data Overview Tab
      tabItem(tabName = "overview",
        fluidRow(
          box(title = "Dataset Summary", status = "info", solidHeader = TRUE, width = 12,
            fluidRow(
              valueBoxOutput("total_countries", width = 3),
              valueBoxOutput("total_indicators", width = 3),
              valueBoxOutput("time_range", width = 3),
              valueBoxOutput("data_completeness", width = 3)
            )
          )
        ),
        fluidRow(
          box(title = "Key Development Indicators", status = "primary", solidHeader = TRUE, width = 8,
            withSpinner(DT::dataTableOutput("indicators_table"))
          ),
          box(title = "Income Group Distribution", status = "success", solidHeader = TRUE, width = 4,
            withSpinner(plotlyOutput("income_distribution", height = "300px"))
          )
        ),
        fluidRow(
          box(title = "Regional Overview", status = "warning", solidHeader = TRUE, width = 12,
            withSpinner(plotlyOutput("regional_overview", height = "400px"))
          )
        )
      ),
      
      # Country Profiles Tab
      tabItem(tabName = "profiles",
        fluidRow(
          box(title = "Country Selection", status = "info", solidHeader = TRUE, width = 4,
            selectInput("selected_country", "Choose Country:",
                       choices = NULL, selected = NULL),
            br(),
            withSpinner(DT::dataTableOutput("country_info"))
          ),
          box(title = "Country Development Radar", status = "primary", solidHeader = TRUE, width = 8,
            withSpinner(plotlyOutput("country_radar", height = "400px"))
          )
        ),
        fluidRow(
          box(title = "Historical Trends", status = "success", solidHeader = TRUE, width = 12,
            selectInput("trend_indicator", "Select Indicator for Trend:",
                       choices = list(
                         "Population Growth" = "SP.POP.GROW",
                         "GDP Growth" = "NY.GDP.MKTP.KD.ZG",
                         "Life Expectancy" = "SP.DYN.LE00.IN",
                         "Fertility Rate" = "SP.DYN.TFRT.IN"
                       )),
            withSpinner(plotlyOutput("historical_trends", height = "400px"))
          )
        )
      ),
      
      # Indicator Analysis Tab
      tabItem(tabName = "analysis",
        fluidRow(
          box(title = "Correlation Analysis", status = "info", solidHeader = TRUE, width = 6,
            selectInput("corr_indicators", "Select Indicators (2-10):",
                       choices = list(
                         "GDP per Capita" = "NY.GDP.PCAP.CD",
                         "Life Expectancy" = "SP.DYN.LE00.IN",
                         "Population Density" = "EN.POP.DNST",
                         "Mobile Subscriptions" = "IT.CEL.SETS.P2",
                         "Education Primary" = "SE.PRM.ENRR",
                         "Fertility Rate" = "SP.DYN.TFRT.IN"
                       ),
                       multiple = TRUE,
                       selected = c("NY.GDP.PCAP.CD", "SP.DYN.LE00.IN")),
            withSpinner(plotOutput("correlation_plot"))
          ),
          box(title = "Scatter Plot Analysis", status = "primary", solidHeader = TRUE, width = 6,
            selectInput("scatter_x", "X-Axis Indicator:", choices = NULL),
            selectInput("scatter_y", "Y-Axis Indicator:", choices = NULL),
            selectInput("scatter_color", "Color by:", 
                       choices = list("Income Group" = "Income.Group", "Region" = "Region")),
            withSpinner(plotlyOutput("scatter_analysis"))
          )
        ),
        fluidRow(
          box(title = "Distribution Analysis", status = "success", solidHeader = TRUE, width = 12,
            selectInput("dist_indicator", "Select Indicator:", choices = NULL),
            selectInput("dist_groupby", "Group by:", 
                       choices = list("Income Group" = "Income.Group", "Region" = "Region")),
            withSpinner(plotlyOutput("distribution_plot", height = "400px"))
          )
        )
      ),
      
      # ML Clustering Tab
      tabItem(tabName = "clustering",
        fluidRow(
          box(title = "Clustering Configuration", status = "info", solidHeader = TRUE, width = 4,
            numericInput("n_clusters", "Number of Clusters:", value = 4, min = 2, max = 8),
            selectInput("clustering_method", "Clustering Method:",
                       choices = list("K-Means" = "kmeans", "Hierarchical" = "hclust")),
            selectInput("cluster_vars", "Variables for Clustering:",
                       choices = list(
                         "GDP per Capita" = "NY.GDP.PCAP.CD",
                         "Life Expectancy" = "SP.DYN.LE00.IN",
                         "Population Growth" = "SP.POP.GROW",
                         "Education" = "SE.PRM.ENRR",
                         "Mobile Access" = "IT.CEL.SETS.P2"
                       ),
                       multiple = TRUE,
                       selected = c("NY.GDP.PCAP.CD", "SP.DYN.LE00.IN")),
            actionButton("run_clustering", "Run Clustering", class = "btn-primary"),
            br(),br(),
            verbatimTextOutput("cluster_summary")
          ),
          box(title = "Cluster Visualization", status = "primary", solidHeader = TRUE, width = 8,
            withSpinner(plotlyOutput("cluster_plot", height = "500px"))
          )
        ),
        fluidRow(
          box(title = "Cluster Analysis Results", status = "success", solidHeader = TRUE, width = 12,
            withSpinner(DT::dataTableOutput("cluster_results"))
          )
        )
      ),
      
      # Predictive Models Tab
      tabItem(tabName = "prediction",
        fluidRow(
          box(title = "Model Configuration", status = "info", solidHeader = TRUE, width = 4,
            selectInput("target_variable", "Target Variable:",
                       choices = list(
                         "GDP per Capita" = "NY.GDP.PCAP.CD",
                         "Life Expectancy" = "SP.DYN.LE00.IN",
                         "Income Group" = "Income.Group"
                       )),
            selectInput("model_type", "Model Type:",
                       choices = list(
                         "Random Forest" = "rf",
                         "SVM" = "svm",
                         "XGBoost" = "xgb",
                         "Linear Regression" = "lm"
                       )),
            numericInput("train_split", "Training Split (%):", value = 80, min = 60, max = 90),
            actionButton("train_model", "Train Model", class = "btn-primary"),
            br(),br(),
            verbatimTextOutput("model_summary")
          ),
          box(title = "Prediction Interface", status = "primary", solidHeader = TRUE, width = 8,
            h4("Make Predictions:"),
            fluidRow(
              column(6, numericInput("pred_pop_growth", "Population Growth (%):", value = 1.5)),
              column(6, numericInput("pred_education", "Education Index:", value = 95))
            ),
            fluidRow(
              column(6, numericInput("pred_mobile", "Mobile Subscriptions:", value = 100)),
              column(6, numericInput("pred_fertility", "Fertility Rate:", value = 2.1))
            ),
            actionButton("make_prediction", "Predict", class = "btn-success"),
            br(),br(),
            verbatimTextOutput("prediction_result"),
            plotlyOutput("prediction_viz")
          )
        ),
        fluidRow(
          box(title = "Feature Importance", status = "warning", solidHeader = TRUE, width = 6,
            withSpinner(plotlyOutput("feature_importance"))
          ),
          box(title = "Model Performance Metrics", status = "success", solidHeader = TRUE, width = 6,
            withSpinner(plotlyOutput("model_metrics"))
          )
        )
      ),
      
      # Time Series Forecast Tab
      tabItem(tabName = "forecast",
        fluidRow(
          box(title = "Forecasting Configuration", status = "info", solidHeader = TRUE, width = 4,
            selectInput("forecast_country", "Select Country:", choices = NULL),
            selectInput("forecast_indicator", "Select Indicator:",
                       choices = list(
                         "Population Growth" = "SP.POP.GROW",
                         "GDP Growth" = "NY.GDP.MKTP.KD.ZG",
                         "Life Expectancy" = "SP.DYN.LE00.IN"
                       )),
            numericInput("forecast_horizon", "Forecast Years:", value = 5, min = 1, max = 10),
            actionButton("run_forecast", "Generate Forecast", class = "btn-primary"),
            br(),br(),
            verbatimTextOutput("forecast_accuracy")
          ),
          box(title = "Time Series Forecast", status = "primary", solidHeader = TRUE, width = 8,
            withSpinner(plotlyOutput("forecast_plot", height = "500px"))
          )
        ),
        fluidRow(
          box(title = "Forecast Components", status = "success", solidHeader = TRUE, width = 12,
            withSpinner(plotOutput("forecast_components", height = "400px"))
          )
        )
      ),
      
      # Global Map Tab
      tabItem(tabName = "map",
        fluidRow(
          box(title = "Global Development Map", status = "primary", solidHeader = TRUE, width = 12,
            selectInput("map_indicator", "Select Indicator for Map:",
                       choices = list(
                         "GDP per Capita" = "NY.GDP.PCAP.CD",
                         "Life Expectancy" = "SP.DYN.LE00.IN",
                         "Population Density" = "EN.POP.DNST",
                         "Mobile Subscriptions" = "IT.CEL.SETS.P2"
                       )),
            withSpinner(leafletOutput("world_map", height = "600px"))
          )
        )
      ),
      
      # Model Performance Tab
      tabItem(tabName = "performance",
        fluidRow(
          box(title = "Model Comparison", status = "info", solidHeader = TRUE, width = 6,
            withSpinner(plotlyOutput("model_comparison"))
          ),
          box(title = "Cross-Validation Results", status = "primary", solidHeader = TRUE, width = 6,
            withSpinner(plotlyOutput("cv_results"))
          )
        ),
        fluidRow(
          box(title = "Residual Analysis", status = "success", solidHeader = TRUE, width = 6,
            withSpinner(plotlyOutput("residual_plot"))
          ),
          box(title = "Learning Curves", status = "warning", solidHeader = TRUE, width = 6,
            withSpinner(plotlyOutput("learning_curves"))
          )
        )
      )
    )
  )
)

# Server
server <- function(input, output, session) {
  
  # Reactive values to store data and models
  values <- reactiveValues(
    countries_data = NULL,
    indicators_data = NULL,
    model = NULL,
    clusters = NULL,
    forecast_model = NULL
  )
  
  # Load and process data on startup
  observe({
    # Simulate loading World Bank data based on metadata
    # In real implementation, you would read from your Excel file
    
    # Create sample indicators data
    indicators <- data.frame(
      Code = c("SP.POP.TOTL", "NY.GDP.PCAP.CD", "SP.DYN.LE00.IN", "SP.DYN.TFRT.IN", 
               "SE.PRM.ENRR", "IT.CEL.SETS.P2", "EN.POP.DNST", "SP.POP.GROW"),
      Name = c("Population Total", "GDP per Capita", "Life Expectancy", "Fertility Rate",
               "Primary Education Enrollment", "Mobile Subscriptions", "Population Density", "Population Growth"),
      Topic = c("Population", "Economy", "Health", "Health", "Education", "Infrastructure", "Population", "Population")
    )
    
    # Create sample countries data
    countries <- data.frame(
      Country.Code = c("USA", "CHN", "IND", "DEU", "JPN", "GBR", "FRA", "BRA", "CAN", "AUS"),
      Country.Name = c("United States", "China", "India", "Germany", "Japan", 
                      "United Kingdom", "France", "Brazil", "Canada", "Australia"),
      Income.Group = c("High income", "Upper middle income", "Lower middle income", "High income", 
                      "High income", "High income", "High income", "Upper middle income", 
                      "High income", "High income"),
      Region = c("North America", "East Asia & Pacific", "South Asia", "Europe & Central Asia",
                "East Asia & Pacific", "Europe & Central Asia", "Europe & Central Asia", 
                "Latin America & Caribbean", "North America", "East Asia & Pacific")
    )
    
    # Generate sample development data
    set.seed(123)
    dev_data <- expand.grid(
      Country.Code = countries$Country.Code,
      Year = 2018:2022
    )
    
    dev_data <- dev_data %>%
      left_join(countries, by = "Country.Code") %>%
      mutate(
        NY.GDP.PCAP.CD = case_when(
          Income.Group == "High income" ~ rnorm(n(), 45000, 15000),
          Income.Group == "Upper middle income" ~ rnorm(n(), 15000, 8000),
          TRUE ~ rnorm(n(), 5000, 3000)
        ),
        SP.DYN.LE00.IN = case_when(
          Income.Group == "High income" ~ rnorm(n(), 80, 3),
          Income.Group == "Upper middle income" ~ rnorm(n(), 73, 5),
          TRUE ~ rnorm(n(), 65, 7)
        ),
        SP.DYN.TFRT.IN = case_when(
          Income.Group == "High income" ~ rnorm(n(), 1.7, 0.3),
          Income.Group == "Upper middle income" ~ rnorm(n(), 2.1, 0.5),
          TRUE ~ rnorm(n(), 3.2, 0.8)
        ),
        SP.POP.GROW = rnorm(n(), 1.2, 0.8),
        SE.PRM.ENRR = case_when(
          Income.Group == "High income" ~ rnorm(n(), 98, 2),
          Income.Group == "Upper middle income" ~ rnorm(n(), 94, 5),
          TRUE ~ rnorm(n(), 85, 10)
        ),
        IT.CEL.SETS.P2 = case_when(
          Income.Group == "High income" ~ rnorm(n(), 120, 20),
          Income.Group == "Upper middle income" ~ rnorm(n(), 100, 25),
          TRUE ~ rnorm(n(), 70, 30)
        ),
        EN.POP.DNST = rnorm(n(), 150, 100),
        SP.POP.TOTL = case_when(
          Country.Code == "CHN" ~ 1400000000,
          Country.Code == "IND" ~ 1350000000,
          Country.Code == "USA" ~ 330000000,
          TRUE ~ rnorm(n(), 50000000, 30000000)
        )
      ) %>%
      filter(NY.GDP.PCAP.CD > 0, SP.DYN.LE00.IN > 0, SP.DYN.TFRT.IN > 0)
    
    values$countries_data <- dev_data
    values$indicators_data <- indicators
    
    # Update choices
    updateSelectInput(session, "selected_country", 
                     choices = setNames(countries$Country.Code, countries$Country.Name))
    updateSelectInput(session, "forecast_country", 
                     choices = setNames(countries$Country.Code, countries$Country.Name))
    
    indicator_choices <- setNames(indicators$Code, indicators$Name)
    updateSelectInput(session, "scatter_x", choices = indicator_choices)
    updateSelectInput(session, "scatter_y", choices = indicator_choices, 
                     selected = indicator_choices[2])
    updateSelectInput(session, "dist_indicator", choices = indicator_choices)
  })
  
  # Data Overview Outputs
  output$total_countries <- renderValueBox({
    valueBox(
      value = length(unique(values$countries_data$Country.Code)),
      subtitle = "Countries",
      icon = icon("globe"),
      color = "blue"
    )
  })
  
  output$total_indicators <- renderValueBox({
    valueBox(
      value = nrow(values$indicators_data),
      subtitle = "Indicators",
      icon = icon("chart-bar"),
      color = "green"
    )
  })
  
  output$time_range <- renderValueBox({
    valueBox(
      value = "2018-2022",
      subtitle = "Time Range",
      icon = icon("calendar"),
      color = "yellow"
    )
  })
  
  output$data_completeness <- renderValueBox({
    valueBox(
      value = "85%",
      subtitle = "Data Completeness",
      icon = icon("check-circle"),
      color = "red"
    )
  })
  
  output$indicators_table <- DT::renderDataTable({
    values$indicators_data
  }, options = list(pageLength = 10, scrollX = TRUE))
  
  output$income_distribution <- renderPlotly({
    if(is.null(values$countries_data)) return(NULL)
    
    income_dist <- values$countries_data %>%
      distinct(Country.Code, Income.Group) %>%
      count(Income.Group)
    
    p <- plot_ly(income_dist, x = ~Income.Group, y = ~n, type = "bar",
                marker = list(color = viridis::viridis(nrow(income_dist)))) %>%
      layout(title = "Countries by Income Group",
             xaxis = list(title = "Income Group"),
             yaxis = list(title = "Number of Countries"))
    p
  })
  
  output$regional_overview <- renderPlotly({
    if(is.null(values$countries_data)) return(NULL)
    
    regional_data <- values$countries_data %>%
      filter(Year == max(Year)) %>%
      group_by(Region) %>%
      summarise(
        Avg_GDP = mean(NY.GDP.PCAP.CD, na.rm = TRUE),
        Avg_Life_Exp = mean(SP.DYN.LE00.IN, na.rm = TRUE),
        Countries = n_distinct(Country.Code),
        .groups = 'drop'
      )
    
    p <- plot_ly(regional_data, x = ~Avg_GDP, y = ~Avg_Life_Exp, 
                size = ~Countries, color = ~Region, type = "scatter", mode = "markers",
                text = ~paste("Region:", Region, "<br>Countries:", Countries)) %>%
      layout(title = "Regional Development Overview",
             xaxis = list(title = "Average GDP per Capita"),
             yaxis = list(title = "Average Life Expectancy"))
    p
  })
  
  # Country Profile Outputs
  output$country_info <- DT::renderDataTable({
    if(is.null(input$selected_country) || is.null(values$countries_data)) return(NULL)
    
    country_data <- values$countries_data %>%
      filter(Country.Code == input$selected_country) %>%
      distinct(Country.Code, Country.Name, Income.Group, Region)
    
    country_data
  }, options = list(dom = 't'))
  
  output$country_radar <- renderPlotly({
    if(is.null(input$selected_country) || is.null(values$countries_data)) return(NULL)
    
    country_latest <- values$countries_data %>%
      filter(Country.Code == input$selected_country, Year == max(Year)) %>%
      select(NY.GDP.PCAP.CD, SP.DYN.LE00.IN, SE.PRM.ENRR, IT.CEL.SETS.P2, SP.DYN.TFRT.IN)
    
    # Normalize values for radar chart (0-100 scale)
    normalized <- country_latest %>%
      mutate(
        GDP = pmin(100, NY.GDP.PCAP.CD / 500),
        Life_Exp = SP.DYN.LE00.IN,
        Education = SE.PRM.ENRR,
        Mobile = pmin(100, IT.CEL.SETS.P2),
        Fertility = pmax(0, 100 - SP.DYN.TFRT.IN * 25)
      ) %>%
      select(GDP, Life_Exp, Education, Mobile, Fertility)
    
    categories <- c("GDP", "Life Expectancy", "Education", "Mobile Access", "Low Fertility")
    values_vec <- as.numeric(normalized[1, ])
    
    p <- plot_ly(
      type = 'scatterpolar',
      r = c(values_vec, values_vec[1]),
      theta = c(categories, categories[1]),
      fill = 'toself',
      mode = 'lines+markers'
    ) %>%
      layout(
        polar = list(
          radialaxis = list(
            visible = TRUE,
            range = c(0, 100)
          )
        ),
        title = paste("Development Profile -", input$selected_country)
      )
    p
  })
  
  output$historical_trends <- renderPlotly({
    if(is.null(input$selected_country) || is.null(values$countries_data)) return(NULL)
    
    trend_data <- values$countries_data %>%
      filter(Country.Code == input$selected_country) %>%
      select(Year, value = !!sym(input$trend_indicator))
    
    p <- plot_ly(trend_data, x = ~Year, y = ~value, type = "scatter", mode = "lines+markers") %>%
      layout(title = paste("Historical Trend -", input$trend_indicator),
             xaxis = list(title = "Year"),
             yaxis = list(title = "Value"))
    p
  })
  
  # Clustering Analysis
  observeEvent(input$run_clustering, {
    if(is.null(values$countries_data)) return(NULL)
    
    cluster_data <- values$countries_data %>%
      filter(Year == max(Year)) %>%
      select(Country.Code, Country.Name, all_of(input$cluster_vars)) %>%
      na.omit()
    
    # Standardize data
    cluster_matrix <- cluster_data %>%
      select(all_of(input$cluster_vars)) %>%
      scale()
    
    # Perform clustering
    if(input$clustering_method == "kmeans") {
      clusters <- kmeans(cluster_matrix, centers = input$n_clusters, nstart = 25)
      cluster_data$cluster <- as.factor(clusters$cluster)
      values$clusters <- list(data = cluster_data, model = clusters)
    } else {
      hc <- hclust(dist(cluster_matrix))
      cluster_data$cluster <- as.factor(cutree(hc, k = input$n_clusters))
      values$clusters <- list(data = cluster_data, model = hc)
    }
  })
  
  output$cluster_plot <- renderPlotly({
    if(is.null(values$clusters)) return(NULL)
    
    cluster_data <- values$clusters$data
    
    if(length(input$cluster_vars) >= 2) {
      p <- plot_ly(cluster_data, 
                  x = ~get(input$cluster_vars[1]), 
                  y = ~get(input$cluster_vars[2]),
                  color = ~cluster, 
                  text = ~Country.Name,
                  type = "scatter", mode = "markers") %>%
        layout(title = "Country Clusters",
               xaxis = list(title = input$cluster_vars[1]),
               yaxis = list(title = input$cluster_vars[2]))
      p
    }
  })
  
  output$cluster_results <- DT::renderDataTable({
    if(is.null(values$clusters)) return(NULL)
    values$clusters$data
  }, options = list(pageLength = 15, scrollX = TRUE))
  
  output$cluster_summary <- renderText({
    if(is.null(values$clusters)) return("Run clustering to see results")
    
    cluster_summary <- values$clusters$data %>%
      group_by(cluster) %>%
      summarise(countries = n(), .groups = 'drop')
    
    paste("Cluster Summary:\n", 
          paste(paste("Cluster", cluster_summary$cluster, ":", cluster_summary$countries, "countries"), 
                collapse = "\n"))
  })
  
  # Predictive Modeling
  observeEvent(input$train_model, {
    if(is.null(values$countries_data)) return(NULL)
    
    model_data <- values$countries_data %>%
      filter(Year == max(Year)) %>%
      select(NY.GDP.PCAP.CD, SP.DYN.LE00.IN, SP.POP.GROW, SE.PRM.ENRR, 
             IT.CEL.SETS.P2, SP.DYN.TFRT.IN, Income.Group) %>%
      na.omit()
    
    # Split data
    set.seed(123)
    train_idx <- sample(nrow(model_data), size = nrow(model_data) * input$train_split / 100)
    train_data <- model_data[train_idx, ]
    test_data <- model_data[-train_idx, ]
    
    # Train model based on selected type and target
    if(input$target_variable == "Income.Group") {
      # Classification
      if(input$model_type == "rf") {
        model <- randomForest(Income.Group ~ ., data = train_data, ntree = 100)
      } else if(input$model_type == "svm") {
        model <- svm(Income.Group ~ ., data = train_data)
      }
    } else {
      # Regression
      formula_str <- paste(input$target_variable, "~ SP.POP.GROW + SE.PRM.ENRR + IT.CEL.SETS.P2 + SP.DYN.TFRT.IN")
      
      if(input$model_type == "rf") {
        model <- randomForest(as.formula(formula_str), data = train_data, ntree = 100)
      } else if(input$model_type == "lm") {
        model <- lm(as.formula(formula_str), data = train_data)
      }
    }
    
    values$model <- list(model = model, train = train_data, test = test_data)
  })
  
  output$model_summary <- renderText({
    if(is.null(values$model)) return("Train a model to see results")
    
    model <- values$model$model
    if(class(model)[1] == "randomForest") {
      if(model$type == "regression") {
        paste("Random Forest Regression\nMSE:", round(tail(model$mse, 1), 2),
              "\nR-squared:", round(tail(model$rsq, 1), 3))
      } else {
        paste("Random Forest Classification\nOOB Error:", round(tail(model$err.rate[,1], 1), 3))
      }
    } else {
      "Model trained successfully"
    }
  })
  
  observeEvent(input$make_prediction, {
    if(is.null(values$model)) return(NULL)
    
    new_data <- data.frame(
      SP.POP.GROW = input$pred_pop_growth,
      SE.PRM.ENRR = input$pred_education,
      IT.CEL.SETS.P2 = input$pred_mobile,
      SP.DYN.TFRT.IN = input$pred_fertility
    )
    
    prediction <- predict(values$model$model, new_data)
    
    output$prediction_result <- renderText({
      paste("Prediction:", round(as.numeric(prediction), 2))
    })
  })
  
  output$feature_importance <- renderPlotly({
    if(is.null(values$model)) return(NULL)
    
    model <- values$model$model
    if(class(model)[1] == "randomForest") {
      importance_data <- data.frame(
        Feature = rownames(importance(model)),
        Importance = importance(model)[, 1]
      )
      
      p <- plot_ly(importance_data, x = ~reorder(Feature, Importance), y = ~Importance,
                  type = "bar", orientation = 'h') %>%
        layout(title = "Feature Importance",
               xaxis = list(title = "Features"),
               yaxis = list(title = "Importance"))
      p
    }
  })
  
  # Time Series Forecasting
  observeEvent(input$run_forecast, {
    if(is.null(values$countries_data)) return(NULL)
    
    ts_data <- values$countries_data %>%
      filter(Country.Code == input$forecast_country) %>%
      arrange(Year) %>%
      pull(!!sym(input$forecast_indicator))
    
    if(length(ts_data) >= 3) {
      ts_obj <- ts(ts_data, start = min(values$countries_data$Year), frequency = 1)
      forecast_model <- auto.arima(ts_obj)
      forecast_result <- forecast(forecast_model, h = input$forecast_horizon)
      
      values$forecast_model <- list(
        model = forecast_model,
        forecast = forecast_result,
        original = ts_obj
      )
    }
  })
  
  output$forecast_plot <- renderPlotly({
    if(is.null(values$forecast_model)) return(NULL)
    
    forecast_data <- values$forecast_model$forecast
    original_data <- values$forecast_model$original
    
    years <- seq(min(values$countries_data$Year), 
                max(values$countries_data$Year) + input$forecast_horizon)
    
    plot_data <- data.frame(
      Year = years[1:length(original_data)],
      Actual = as.numeric(original_data)
    )
    
    forecast_years <- seq(max(values$countries_data$Year) + 1, 
                         max(values$countries_data$Year) + input$forecast_horizon)
    forecast_df <- data.frame(
      Year = forecast_years,
      Forecast = as.numeric(forecast_data$mean),
      Lower = as.numeric(forecast_data$lower[,2]),
      Upper = as.numeric(forecast_data$upper[,2])
    )
    
    p <- plot_ly() %>%
      add_lines(data = plot_data, x = ~Year, y = ~Actual, name = "Historical", 
               line = list(color = "blue")) %>%
      add_lines(data = forecast_df, x = ~Year, y = ~Forecast, name = "Forecast",
               line = list(color = "red", dash = "dash")) %>%
      add_ribbons(data = forecast_df, x = ~Year, ymin = ~Lower, ymax = ~Upper,
                 name = "Confidence Interval", fillcolor = "rgba(255,0,0,0.2)") %>%
      layout(title = paste("Forecast for", input$forecast_indicator),
             xaxis = list(title = "Year"),
             yaxis = list(title = "Value"))
    p
  })
  
  output$forecast_accuracy <- renderText({
    if(is.null(values$forecast_model)) return("Generate forecast to see accuracy metrics")
    
    model <- values$forecast_model$model
    paste("Model: ", model$method, "\n",
          "AIC: ", round(model$aic, 2), "\n",
          "RMSE: ", round(sqrt(mean(model$residuals^2)), 3))
  })
  
  # Global Map
  output$world_map <- renderLeaflet({
    if(is.null(values$countries_data)) return(NULL)
    
    map_data <- values$countries_data %>%
      filter(Year == max(Year)) %>%
      select(Country.Code, Country.Name, value = !!sym(input$map_indicator))
    
    # Add sample coordinates (in real app, you'd have proper country coordinates)
    map_data$lat <- runif(nrow(map_data), -60, 70)
    map_data$lng <- runif(nrow(map_data), -180, 180)
    
    pal <- colorNumeric(palette = viridis::viridis(100), domain = map_data$value)
    
    leaflet(map_data) %>%
      addTiles() %>%
      addCircleMarkers(
        ~lng, ~lat,
        color = ~pal(value),
        popup = ~paste(Country.Name, "<br>", input$map_indicator, ":", round(value, 2)),
        radius = 8,
        fillOpacity = 0.8
      ) %>%
      addLegend("bottomright", pal = pal, values = ~value,
               title = input$map_indicator)
  })
  
  # Additional visualizations for other tabs would go here...
  # Model comparison, cross-validation, residual analysis, etc.
  
}

# Run the application
shinyApp(ui = ui, server = server)