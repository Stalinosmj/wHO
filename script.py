# Create comprehensive R code files for the World Development Indicators project
import os

# Create the main Shiny app.R file
app_r_content = '''
# World Development Indicators Shiny Dashboard
# ICSA9PR4 - Case Study and Minor Project
# Author: Student Name
# Date: August 2025

# Load required libraries
library(shiny)
library(shinydashboard)
library(DT)
library(plotly)
library(leaflet)
library(corrplot)
library(randomForest)
library(caret)
library(dplyr)
library(tidyr)
library(ggplot2)
library(readr)
library(VIM)
library(mice)
library(knitr)
library(rmarkdown)

# Source utility functions
source("utils/data_preprocessing.R")
source("utils/visualization_functions.R")
source("utils/ml_models.R")

# Load and preprocess data
wdi_data <- read_csv("data/world_development_indicators.csv")
processed_data <- preprocess_wdi_data(wdi_data)

# Define UI
ui <- dashboardPage(
  dashboardHeader(title = "World Development Indicators Analysis"),
  
  dashboardSidebar(
    sidebarMenu(
      menuItem("Overview", tabName = "overview", icon = icon("globe")),
      menuItem("Data Explorer", tabName = "explorer", icon = icon("search")),
      menuItem("Country Comparison", tabName = "comparison", icon = icon("balance-scale")),
      menuItem("Predictive Models", tabName = "models", icon = icon("chart-line")),
      menuItem("Report Generator", tabName = "report", icon = icon("file-pdf"))
    )
  ),
  
  dashboardBody(
    tags$head(
      tags$link(rel = "stylesheet", type = "text/css", href = "custom.css")
    ),
    
    tabItems(
      # Overview Tab
      tabItem(tabName = "overview",
        fluidRow(
          box(
            title = "Global Overview Controls", status = "primary", solidHeader = TRUE,
            width = 12,
            column(4,
              selectInput("overview_indicator", "Select Indicator:",
                choices = get_indicator_choices(),
                selected = "GDP.per.capita")
            ),
            column(4,
              sliderInput("overview_year", "Select Year:",
                min = 2000, max = 2020, value = 2020, step = 1)
            ),
            column(4,
              selectInput("overview_region", "Filter by Region:",
                choices = c("All" = "all", get_region_choices()),
                selected = "all")
            )
          )
        ),
        
        fluidRow(
          box(
            title = "World Map", status = "success", solidHeader = TRUE,
            width = 8, height = "500px",
            leafletOutput("world_map", height = "450px")
          ),
          box(
            title = "Global Statistics", status = "info", solidHeader = TRUE,
            width = 4, height = "500px",
            valueBoxOutput("global_avg", width = 12),
            valueBoxOutput("country_count", width = 12),
            valueBoxOutput("data_completeness", width = 12)
          )
        ),
        
        fluidRow(
          box(
            title = "Global Trends", status = "warning", solidHeader = TRUE,
            width = 12, height = "400px",
            plotlyOutput("global_trends", height = "350px")
          )
        )
      ),
      
      # Data Explorer Tab
      tabItem(tabName = "explorer",
        fluidRow(
          box(
            title = "Data Table", status = "primary", solidHeader = TRUE,
            width = 12,
            DT::dataTableOutput("data_table")
          )
        ),
        
        fluidRow(
          box(
            title = "Correlation Matrix", status = "success", solidHeader = TRUE,
            width = 6,
            plotOutput("correlation_matrix")
          ),
          box(
            title = "Missing Data Pattern", status = "warning", solidHeader = TRUE,
            width = 6,
            plotOutput("missing_data_plot")
          )
        ),
        
        fluidRow(
          box(
            title = "Variable Relationships", status = "info", solidHeader = TRUE,
            width = 12,
            column(6,
              selectInput("scatter_x", "X-axis Variable:",
                choices = get_numeric_variables())
            ),
            column(6,
              selectInput("scatter_y", "Y-axis Variable:",
                choices = get_numeric_variables(), selected = "Life.expectancy")
            ),
            plotlyOutput("scatter_plot")
          )
        )
      ),
      
      # Country Comparison Tab
      tabItem(tabName = "comparison",
        fluidRow(
          box(
            title = "Country Selection", status = "primary", solidHeader = TRUE,
            width = 12,
            column(6,
              selectizeInput("comparison_countries", "Select Countries (max 5):",
                choices = get_country_choices(),
                multiple = TRUE,
                options = list(maxItems = 5))
            ),
            column(6,
              selectInput("comparison_indicators", "Select Indicators:",
                choices = get_indicator_choices(),
                multiple = TRUE,
                selected = c("GDP.per.capita", "Life.expectancy", "Unemployment.rate"))
            )
          )
        ),
        
        fluidRow(
          box(
            title = "Radar Chart Comparison", status = "success", solidHeader = TRUE,
            width = 6,
            plotlyOutput("radar_chart")
          ),
          box(
            title = "Time Series Comparison", status = "info", solidHeader = TRUE,
            width = 6,
            plotlyOutput("time_series_comparison")
          )
        ),
        
        fluidRow(
          box(
            title = "Statistical Tests", status = "warning", solidHeader = TRUE,
            width = 12,
            verbatimTextOutput("statistical_tests")
          )
        )
      ),
      
      # Predictive Models Tab
      tabItem(tabName = "models",
        fluidRow(
          box(
            title = "Model Configuration", status = "primary", solidHeader = TRUE,
            width = 12,
            column(4,
              selectInput("target_variable", "Target Variable:",
                choices = get_numeric_variables())
            ),
            column(4,
              selectizeInput("predictor_variables", "Predictor Variables:",
                choices = get_numeric_variables(),
                multiple = TRUE)
            ),
            column(4,
              actionButton("train_model", "Train Models", 
                class = "btn-success", style = "margin-top: 25px;")
            )
          )
        ),
        
        fluidRow(
          box(
            title = "Model Performance", status = "success", solidHeader = TRUE,
            width = 6,
            tableOutput("model_performance")
          ),
          box(
            title = "Feature Importance", status = "info", solidHeader = TRUE,
            width = 6,
            plotOutput("feature_importance")
          )
        ),
        
        fluidRow(
          box(
            title = "Prediction Tool", status = "warning", solidHeader = TRUE,
            width = 12,
            uiOutput("prediction_inputs"),
            hr(),
            h4("Prediction Results:"),
            verbatimTextOutput("prediction_results")
          )
        )
      ),
      
      # Report Generator Tab
      tabItem(tabName = "report",
        fluidRow(
          box(
            title = "Report Configuration", status = "primary", solidHeader = TRUE,
            width = 12,
            column(4,
              textInput("report_title", "Report Title:", 
                value = "World Development Analysis")
            ),
            column(4,
              selectizeInput("report_countries", "Countries to Include:",
                choices = get_country_choices(),
                multiple = TRUE)
            ),
            column(4,
              selectizeInput("report_indicators", "Indicators to Include:",
                choices = get_indicator_choices(),
                multiple = TRUE)
            )
          )
        ),
        
        fluidRow(
          box(
            title = "Report Preview", status = "success", solidHeader = TRUE,
            width = 8,
            uiOutput("report_preview")
          ),
          box(
            title = "Download Options", status = "info", solidHeader = TRUE,
            width = 4,
            br(),
            downloadButton("download_pdf", "Download PDF Report",
              class = "btn btn-primary btn-block"),
            br(), br(),
            downloadButton("download_data", "Download Filtered Data",
              class = "btn btn-secondary btn-block"),
            br(), br(),
            h4("Report Statistics:"),
            verbatimTextOutput("report_stats")
          )
        )
      )
    )
  )
)

# Define Server
server <- function(input, output, session) {
  
  # Reactive values
  values <- reactiveValues()
  
  # Overview Tab Outputs
  output$world_map <- renderLeaflet({
    create_world_map(processed_data, input$overview_indicator, input$overview_year)
  })
  
  output$global_avg <- renderValueBox({
    valueBox(
      value = calculate_global_average(processed_data, input$overview_indicator, input$overview_year),
      subtitle = paste("Global Average", input$overview_indicator),
      icon = icon("globe"),
      color = "blue"
    )
  })
  
  output$country_count <- renderValueBox({
    valueBox(
      value = count_countries_with_data(processed_data, input$overview_indicator, input$overview_year),
      subtitle = "Countries with Data",
      icon = icon("flag"),
      color = "green"
    )
  })
  
  output$data_completeness <- renderValueBox({
    valueBox(
      value = paste0(calculate_completeness(processed_data, input$overview_indicator), "%"),
      subtitle = "Data Completeness",
      icon = icon("check-circle"),
      color = "yellow"
    )
  })
  
  output$global_trends <- renderPlotly({
    create_global_trends_plot(processed_data, input$overview_indicator)
  })
  
  # Data Explorer Tab Outputs
  output$data_table <- DT::renderDataTable({
    DT::datatable(processed_data, 
      options = list(scrollX = TRUE, pageLength = 25),
      filter = "top"
    )
  })
  
  output$correlation_matrix <- renderPlot({
    create_correlation_matrix(processed_data)
  })
  
  output$missing_data_plot <- renderPlot({
    create_missing_data_plot(processed_data)
  })
  
  output$scatter_plot <- renderPlotly({
    create_scatter_plot(processed_data, input$scatter_x, input$scatter_y)
  })
  
  # Country Comparison Tab Outputs
  output$radar_chart <- renderPlotly({
    req(input$comparison_countries, input$comparison_indicators)
    create_radar_chart(processed_data, input$comparison_countries, input$comparison_indicators)
  })
  
  output$time_series_comparison <- renderPlotly({
    req(input$comparison_countries)
    create_time_series_comparison(processed_data, input$comparison_countries, input$comparison_indicators[1])
  })
  
  output$statistical_tests <- renderPrint({
    req(input$comparison_countries, input$comparison_indicators)
    perform_statistical_tests(processed_data, input$comparison_countries, input$comparison_indicators)
  })
  
  # Predictive Models Tab Outputs
  observeEvent(input$train_model, {
    req(input$target_variable, input$predictor_variables)
    
    withProgress(message = "Training models...", value = 0, {
      incProgress(0.3, detail = "Preparing data...")
      model_data <- prepare_model_data(processed_data, input$target_variable, input$predictor_variables)
      
      incProgress(0.3, detail = "Training linear regression...")
      lm_model <- train_linear_model(model_data)
      
      incProgress(0.3, detail = "Training random forest...")
      rf_model <- train_random_forest(model_data)
      
      values$models <- list(lm = lm_model, rf = rf_model)
      values$model_data <- model_data
      
      incProgress(0.1, detail = "Complete!")
    })
  })
  
  output$model_performance <- renderTable({
    req(values$models)
    evaluate_models(values$models, values$model_data)
  })
  
  output$feature_importance <- renderPlot({
    req(values$models)
    plot_feature_importance(values$models$rf)
  })
  
  output$prediction_inputs <- renderUI({
    req(input$predictor_variables)
    create_prediction_inputs(input$predictor_variables)
  })
  
  output$prediction_results <- renderPrint({
    req(values$models, input$predictor_variables)
    
    # Collect prediction inputs
    pred_inputs <- sapply(input$predictor_variables, function(var) {
      input[[paste0("pred_", var)]]
    })
    
    if(all(!is.null(pred_inputs))) {
      make_predictions(values$models, pred_inputs)
    }
  })
  
  # Report Generator Tab Outputs
  output$report_preview <- renderUI({
    generate_report_preview(processed_data, input$report_countries, input$report_indicators)
  })
  
  output$report_stats <- renderPrint({
    calculate_report_statistics(processed_data, input$report_countries, input$report_indicators)
  })
  
  output$download_pdf <- downloadHandler(
    filename = function() {
      paste0(gsub(" ", "_", input$report_title), "_", Sys.Date(), ".pdf")
    },
    content = function(file) {
      generate_pdf_report(processed_data, input$report_countries, 
                         input$report_indicators, input$report_title, file)
    }
  )
  
  output$download_data <- downloadHandler(
    filename = function() {
      paste0("WDI_filtered_data_", Sys.Date(), ".csv")
    },
    content = function(file) {
      filtered_data <- filter_data_for_report(processed_data, input$report_countries, input$report_indicators)
      write.csv(filtered_data, file, row.names = FALSE)
    }
  )
}

# Run the application
shinyApp(ui = ui, server = server)
'''

with open('app.R', 'w') as f:
    f.write(app_r_content)

print("Created app.R file")