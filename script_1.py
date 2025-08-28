# Create utility functions for data preprocessing
import os
os.makedirs('utils', exist_ok=True)

# Data preprocessing functions
data_preprocessing_content = '''
# Data Preprocessing Functions for WDI Analysis
# Author: Student Name
# Date: August 2025

# Load required libraries
library(dplyr)
library(tidyr)
library(VIM)
library(mice)
library(stringr)

#' Preprocess World Development Indicators Data
#' 
#' This function cleans and preprocesses the WDI dataset for analysis
#' 
#' @param raw_data Raw WDI dataset
#' @return Cleaned and preprocessed dataset
preprocess_wdi_data <- function(raw_data) {
  
  # Step 1: Data Inspection and Cleaning
  cat("Starting data preprocessing...\\n")
  cat("Original dataset dimensions:", dim(raw_data), "\\n")
  
  # Remove completely empty rows and columns
  raw_data <- raw_data[rowSums(is.na(raw_data)) != ncol(raw_data), ]
  raw_data <- raw_data[, colSums(is.na(raw_data)) != nrow(raw_data)]
  
  # Step 2: Handle Missing Values
  # Calculate missing value ratios for each column
  missing_ratios <- sapply(raw_data, function(x) sum(is.na(x)) / length(x))
  cat("Variables with high missing rates (>80%):", 
      names(missing_ratios[missing_ratios > 0.8]), "\\n")
  
  # Remove variables with more than 80% missing values
  raw_data <- raw_data[, missing_ratios <= 0.8]
  
  # Step 3: Data Type Conversion
  # Ensure numeric columns are properly formatted
  numeric_cols <- c("GDP.per.capita", "Life.expectancy", "Population", 
                   "Unemployment.rate", "CO2.emissions", "Internet.users")
  
  for(col in numeric_cols) {
    if(col %in% names(raw_data)) {
      raw_data[[col]] <- as.numeric(raw_data[[col]])
    }
  }
  
  # Step 4: Feature Engineering
  # Create income groups based on GDP per capita
  if("GDP.per.capita" %in% names(raw_data)) {
    raw_data$Income.Group <- cut(raw_data$GDP.per.capita,
      breaks = c(0, 1036, 4045, 12536, Inf),
      labels = c("Low", "Lower-Middle", "Upper-Middle", "High"),
      include.lowest = TRUE)
  }
  
  # Create development level based on multiple indicators
  if(all(c("GDP.per.capita", "Life.expectancy", "Internet.users") %in% names(raw_data))) {
    raw_data$Development.Index <- create_development_index(raw_data)
  }
  
  # Step 5: Outlier Detection and Treatment
  raw_data <- handle_outliers(raw_data, numeric_cols)
  
  # Step 6: Data Imputation for remaining missing values
  raw_data <- impute_missing_values(raw_data)
  
  cat("Final dataset dimensions:", dim(raw_data), "\\n")
  cat("Preprocessing completed successfully!\\n")
  
  return(raw_data)
}

#' Create Development Index
#' 
#' Creates a composite development index based on multiple indicators
#' 
#' @param data Dataset containing development indicators
#' @return Development index scores
create_development_index <- function(data) {
  
  # Normalize indicators to 0-1 scale
  gdp_norm <- (data$GDP.per.capita - min(data$GDP.per.capita, na.rm = TRUE)) / 
              (max(data$GDP.per.capita, na.rm = TRUE) - min(data$GDP.per.capita, na.rm = TRUE))
  
  life_norm <- (data$Life.expectancy - min(data$Life.expectancy, na.rm = TRUE)) / 
               (max(data$Life.expectancy, na.rm = TRUE) - min(data$Life.expectancy, na.rm = TRUE))
  
  internet_norm <- data$Internet.users / 100
  
  # Calculate composite index (geometric mean)
  dev_index <- (gdp_norm * life_norm * internet_norm)^(1/3)
  
  return(dev_index)
}

#' Handle Outliers
#' 
#' Detects and handles outliers using IQR method
#' 
#' @param data Dataset
#' @param numeric_columns Numeric columns to check for outliers
#' @return Dataset with outliers handled
handle_outliers <- function(data, numeric_columns) {
  
  for(col in numeric_columns) {
    if(col %in% names(data)) {
      Q1 <- quantile(data[[col]], 0.25, na.rm = TRUE)
      Q3 <- quantile(data[[col]], 0.75, na.rm = TRUE)
      IQR <- Q3 - Q1
      
      lower_bound <- Q1 - 1.5 * IQR
      upper_bound <- Q3 + 1.5 * IQR
      
      # Cap outliers instead of removing them
      data[[col]][data[[col]] < lower_bound] <- lower_bound
      data[[col]][data[[col]] > upper_bound] <- upper_bound
      
      cat("Outliers handled for", col, "\\n")
    }
  }
  
  return(data)
}

#' Impute Missing Values
#' 
#' Uses multiple imputation for missing values
#' 
#' @param data Dataset with missing values
#' @return Dataset with imputed values
impute_missing_values <- function(data) {
  
  # Separate numeric and categorical columns
  numeric_cols <- sapply(data, is.numeric)
  
  # For numeric columns, use MICE imputation
  if(any(numeric_cols)) {
    numeric_data <- data[, numeric_cols]
    
    # Check if there are missing values in numeric columns
    if(any(is.na(numeric_data))) {
      mice_imputed <- mice(numeric_data, m = 5, method = "pmm", 
                          printFlag = FALSE, seed = 123)
      completed_numeric <- complete(mice_imputed)
      
      data[, numeric_cols] <- completed_numeric
      cat("Missing values imputed for numeric columns\\n")
    }
  }
  
  # For categorical columns, use mode imputation
  categorical_cols <- names(data)[!numeric_cols]
  for(col in categorical_cols) {
    if(any(is.na(data[[col]]))) {
      mode_val <- names(sort(table(data[[col]]), decreasing = TRUE))[1]
      data[[col]][is.na(data[[col]])] <- mode_val
    }
  }
  
  return(data)
}

#' Validate Data Quality
#' 
#' Performs data quality checks
#' 
#' @param data Preprocessed dataset
#' @return List of data quality metrics
validate_data_quality <- function(data) {
  
  quality_metrics <- list()
  
  # Check completeness
  quality_metrics$completeness <- 1 - (sum(is.na(data)) / (nrow(data) * ncol(data)))
  
  # Check for duplicates
  quality_metrics$duplicate_rows <- sum(duplicated(data))
  
  # Check data types
  quality_metrics$numeric_columns <- sum(sapply(data, is.numeric))
  quality_metrics$categorical_columns <- sum(sapply(data, is.factor))
  
  # Check for negative values in indicators that should be positive
  positive_indicators <- c("GDP.per.capita", "Life.expectancy", "Population")
  for(indicator in positive_indicators) {
    if(indicator %in% names(data)) {
      negative_count <- sum(data[[indicator]] < 0, na.rm = TRUE)
      quality_metrics[[paste0(indicator, "_negative_values")]] <- negative_count
    }
  }
  
  return(quality_metrics)
}

#' Get Indicator Choices for UI
#' 
#' Returns list of available indicators for dropdown menus
#' 
#' @return Named vector of indicator choices
get_indicator_choices <- function() {
  choices <- c(
    "GDP per capita" = "GDP.per.capita",
    "Life Expectancy" = "Life.expectancy",
    "Population" = "Population",
    "Unemployment Rate" = "Unemployment.rate",
    "CO2 Emissions" = "CO2.emissions",
    "Internet Users" = "Internet.users"
  )
  return(choices)
}

#' Get Country Choices for UI
#' 
#' Returns list of available countries
#' 
#' @return Vector of country names
get_country_choices <- function() {
  # This would be populated from the actual data
  countries <- c("United States", "China", "Germany", "India", "Brazil",
                "United Kingdom", "Japan", "Canada", "France", "Australia")
  return(countries)
}

#' Get Region Choices for UI
#' 
#' Returns list of available regions
#' 
#' @return Named vector of region choices
get_region_choices <- function() {
  regions <- c(
    "North America" = "north_america",
    "Europe" = "europe",
    "Asia" = "asia",
    "Africa" = "africa",
    "South America" = "south_america",
    "Oceania" = "oceania"
  )
  return(regions)
}

#' Get Numeric Variables
#' 
#' Returns list of numeric variables for analysis
#' 
#' @return Vector of numeric variable names
get_numeric_variables <- function() {
  variables <- c("GDP.per.capita", "Life.expectancy", "Population",
                "Unemployment.rate", "CO2.emissions", "Internet.users")
  return(variables)
}
'''

with open('utils/data_preprocessing.R', 'w') as f:
    f.write(data_preprocessing_content)

print("Created data preprocessing utility file")