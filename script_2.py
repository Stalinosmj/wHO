# Create visualization functions
visualization_functions_content = '''
# Visualization Functions for WDI Analysis
# Author: Student Name
# Date: August 2025

# Load required libraries
library(ggplot2)
library(plotly)
library(leaflet)
library(corrplot)
library(VIM)
library(RColorBrewer)
library(scales)

#' Create World Map Visualization
#' 
#' Creates an interactive world map showing selected indicator
#' 
#' @param data WDI dataset
#' @param indicator Selected indicator
#' @param year Selected year
#' @return Leaflet map object
create_world_map <- function(data, indicator, year) {
  
  # Filter data for selected year
  map_data <- data %>%
    filter(Year == year) %>%
    select(Country, all_of(indicator))
  
  # Create color palette
  pal <- colorNumeric(
    palette = "YlOrRd",
    domain = map_data[[indicator]],
    na.color = "#808080"
  )
  
  # Create leaflet map
  map <- leaflet() %>%
    addTiles() %>%
    setView(lng = 0, lat = 30, zoom = 2)
  
  # Note: In a real implementation, you would add country polygons
  # with addPolygons() and join with the data
  
  return(map)
}

#' Create Global Trends Plot
#' 
#' Shows global trends for selected indicator over time
#' 
#' @param data WDI dataset
#' @param indicator Selected indicator
#' @return Plotly object
create_global_trends_plot <- function(data, indicator) {
  
  # Calculate global averages by year
  trend_data <- data %>%
    group_by(Year) %>%
    summarise(
      Global_Average = mean(!!sym(indicator), na.rm = TRUE),
      .groups = "drop"
    )
  
  # Create plot
  p <- ggplot(trend_data, aes(x = Year, y = Global_Average)) +
    geom_line(color = "steelblue", size = 1.2) +
    geom_point(color = "darkblue", size = 2) +
    labs(
      title = paste("Global Trend:", indicator),
      x = "Year",
      y = indicator,
      subtitle = "Average across all countries"
    ) +
    theme_minimal() +
    theme(
      plot.title = element_text(size = 16, face = "bold"),
      axis.text = element_text(size = 12),
      axis.title = element_text(size = 14)
    )
  
  return(ggplotly(p))
}

#' Create Correlation Matrix
#' 
#' Shows correlation between numeric variables
#' 
#' @param data WDI dataset
#' @return Correlation plot
create_correlation_matrix <- function(data) {
  
  # Select numeric columns
  numeric_data <- data %>%
    select_if(is.numeric) %>%
    select(-Year) # Remove year from correlation
  
  # Calculate correlation matrix
  cor_matrix <- cor(numeric_data, use = "complete.obs")
  
  # Create correlation plot
  corrplot(cor_matrix, 
          method = "color",
          type = "upper",
          order = "hclust",
          tl.cex = 0.8,
          tl.col = "black",
          tl.srt = 45,
          addCoef.col = "black",
          number.cex = 0.7)
}

#' Create Missing Data Plot
#' 
#' Visualizes missing data patterns
#' 
#' @param data WDI dataset
#' @return Missing data plot
create_missing_data_plot <- function(data) {
  
  # Create missing data visualization
  VIM::aggr(data, 
           col = c("navyblue", "red"),
           numbers = TRUE,
           sortVars = TRUE,
           labels = names(data),
           cex.axis = 0.7,
           gap = 3,
           ylab = c("Missing Data Pattern", "Pattern"))
}

#' Create Scatter Plot
#' 
#' Interactive scatter plot between two variables
#' 
#' @param data WDI dataset
#' @param x_var X-axis variable
#' @param y_var Y-axis variable
#' @return Plotly object
create_scatter_plot <- function(data, x_var, y_var) {
  
  # Create scatter plot with regression line
  p <- ggplot(data, aes_string(x = x_var, y = y_var)) +
    geom_point(aes(text = Country), alpha = 0.6, size = 2) +
    geom_smooth(method = "lm", se = TRUE, color = "red") +
    labs(
      title = paste(y_var, "vs", x_var),
      x = x_var,
      y = y_var
    ) +
    theme_minimal()
  
  return(ggplotly(p, tooltip = c("x", "y", "text")))
}

#' Create Radar Chart
#' 
#' Compares countries across multiple indicators
#' 
#' @param data WDI dataset
#' @param countries Selected countries
#' @param indicators Selected indicators
#' @return Plotly radar chart
create_radar_chart <- function(data, countries, indicators) {
  
  # Filter and prepare data
  radar_data <- data %>%
    filter(Country %in% countries) %>%
    select(Country, all_of(indicators)) %>%
    group_by(Country) %>%
    summarise(across(all_of(indicators), mean, na.rm = TRUE), .groups = "drop")
  
  # Normalize data to 0-1 scale
  for(indicator in indicators) {
    min_val <- min(radar_data[[indicator]], na.rm = TRUE)
    max_val <- max(radar_data[[indicator]], na.rm = TRUE)
    radar_data[[indicator]] <- (radar_data[[indicator]] - min_val) / (max_val - min_val)
  }
  
  # Create radar chart using plotly
  fig <- plot_ly(
    type = "scatterpolar",
    mode = "lines+markers"
  )
  
  for(i in 1:nrow(radar_data)) {
    country <- radar_data$Country[i]
    values <- as.numeric(radar_data[i, indicators])
    
    fig <- fig %>% add_trace(
      r = values,
      theta = indicators,
      name = country,
      mode = "lines+markers"
    )
  }
  
  fig <- fig %>% layout(
    polar = list(
      radialaxis = list(
        visible = TRUE,
        range = c(0, 1)
      )
    ),
    title = "Country Comparison Radar Chart"
  )
  
  return(fig)
}

#' Create Time Series Comparison
#' 
#' Shows time series for selected countries and indicator
#' 
#' @param data WDI dataset
#' @param countries Selected countries
#' @param indicator Selected indicator
#' @return Plotly time series plot
create_time_series_comparison <- function(data, countries, indicator) {
  
  # Filter data
  ts_data <- data %>%
    filter(Country %in% countries) %>%
    select(Country, Year, all_of(indicator))
  
  # Create time series plot
  p <- ggplot(ts_data, aes_string(x = "Year", y = indicator, color = "Country")) +
    geom_line(size = 1.2) +
    geom_point(size = 2) +
    labs(
      title = paste("Time Series Comparison:", indicator),
      x = "Year",
      y = indicator
    ) +
    theme_minimal() +
    theme(legend.position = "bottom")
  
  return(ggplotly(p))
}

#' Create Box Plot Comparison
#' 
#' Shows distribution comparison between countries
#' 
#' @param data WDI dataset
#' @param countries Selected countries
#' @param indicator Selected indicator
#' @return Plotly box plot
create_box_plot_comparison <- function(data, countries, indicator) {
  
  # Filter data
  box_data <- data %>%
    filter(Country %in% countries) %>%
    select(Country, all_of(indicator))
  
  # Create box plot
  p <- ggplot(box_data, aes_string(x = "Country", y = indicator, fill = "Country")) +
    geom_boxplot(alpha = 0.7) +
    labs(
      title = paste("Distribution Comparison:", indicator),
      x = "Country",
      y = indicator
    ) +
    theme_minimal() +
    theme(
      axis.text.x = element_text(angle = 45, hjust = 1),
      legend.position = "none"
    )
  
  return(ggplotly(p))
}

#' Create Animated Time Series
#' 
#' Animated visualization showing changes over time
#' 
#' @param data WDI dataset
#' @param indicator Selected indicator
#' @return Plotly animated plot
create_animated_time_series <- function(data, indicator) {
  
  # Prepare data for animation
  anim_data <- data %>%
    select(Country, Year, all_of(indicator)) %>%
    arrange(Year)
  
  # Create animated scatter plot
  p <- anim_data %>%
    plot_ly(
      x = ~Year,
      y = ~get(indicator),
      color = ~Country,
      frame = ~Year,
      type = "scatter",
      mode = "markers",
      marker = list(size = 10, opacity = 0.7),
      text = ~paste("Country:", Country, "<br>", indicator, ":", get(indicator)),
      hovertemplate = "%{text}<extra></extra>"
    ) %>%
    layout(
      title = paste("Animated Time Series:", indicator),
      xaxis = list(title = "Year"),
      yaxis = list(title = indicator)
    ) %>%
    animation_opts(
      frame = 1000,
      transition = 500,
      redraw = FALSE
    )
  
  return(p)
}

#' Calculate Global Statistics
#' 
#' Calculates summary statistics for display
#' 
#' @param data WDI dataset
#' @param indicator Selected indicator
#' @param year Selected year
#' @return Global average value
calculate_global_average <- function(data, indicator, year) {
  avg <- data %>%
    filter(Year == year) %>%
    summarise(avg = mean(!!sym(indicator), na.rm = TRUE)) %>%
    pull(avg)
  
  return(round(avg, 2))
}

#' Count Countries with Data
#' 
#' Counts countries with available data
#' 
#' @param data WDI dataset
#' @param indicator Selected indicator
#' @param year Selected year
#' @return Number of countries
count_countries_with_data <- function(data, indicator, year) {
  count <- data %>%
    filter(Year == year, !is.na(!!sym(indicator))) %>%
    nrow()
  
  return(count)
}

#' Calculate Data Completeness
#' 
#' Calculates percentage of non-missing values
#' 
#' @param data WDI dataset
#' @param indicator Selected indicator
#' @return Completeness percentage
calculate_completeness <- function(data, indicator) {
  completeness <- data %>%
    summarise(complete = 1 - sum(is.na(!!sym(indicator))) / n()) %>%
    pull(complete)
  
  return(round(completeness * 100, 1))
}

#' Create Histogram
#' 
#' Shows distribution of selected indicator
#' 
#' @param data WDI dataset
#' @param indicator Selected indicator
#' @return Plotly histogram
create_histogram <- function(data, indicator) {
  
  p <- ggplot(data, aes_string(x = indicator)) +
    geom_histogram(bins = 30, fill = "steelblue", alpha = 0.7, color = "white") +
    labs(
      title = paste("Distribution of", indicator),
      x = indicator,
      y = "Frequency"
    ) +
    theme_minimal()
  
  return(ggplotly(p))
}
'''

with open('utils/visualization_functions.R', 'w') as f:
    f.write(visualization_functions_content)

print("Created visualization functions utility file")