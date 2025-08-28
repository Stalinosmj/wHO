# Create machine learning models utility file
ml_models_content = '''
# Machine Learning Models for WDI Analysis
# Author: Student Name
# Date: August 2025

# Load required libraries
library(caret)
library(randomForest)
library(e1071)
library(glmnet)
library(rpart)
library(rpart.plot)
library(pROC)
library(VIP)

#' Prepare Model Data
#' 
#' Prepares data for machine learning models
#' 
#' @param data WDI dataset
#' @param target_var Target variable name
#' @param predictor_vars Predictor variable names
#' @return List containing training and test data
prepare_model_data <- function(data, target_var, predictor_vars) {
  
  # Select relevant columns and remove missing values
  model_data <- data %>%
    select(all_of(c(target_var, predictor_vars))) %>%
    na.omit()
  
  # Create train/test split (80/20)
  set.seed(123)
  train_index <- createDataPartition(model_data[[target_var]], 
                                   p = 0.8, 
                                   list = FALSE)
  
  train_data <- model_data[train_index, ]
  test_data <- model_data[-train_index, ]
  
  return(list(
    train = train_data,
    test = test_data,
    full = model_data,
    target = target_var,
    predictors = predictor_vars
  ))
}

#' Train Linear Regression Model
#' 
#' Trains a linear regression model
#' 
#' @param model_data Prepared model data
#' @return Trained linear model
train_linear_model <- function(model_data) {
  
  # Create formula
  formula <- as.formula(paste(model_data$target, "~", 
                             paste(model_data$predictors, collapse = " + ")))
  
  # Train model
  lm_model <- train(
    formula,
    data = model_data$train,
    method = "lm",
    trControl = trainControl(method = "cv", number = 5),
    preProcess = c("center", "scale")
  )
  
  return(lm_model)
}

#' Train Random Forest Model
#' 
#' Trains a random forest model
#' 
#' @param model_data Prepared model data
#' @return Trained random forest model
train_random_forest <- function(model_data) {
  
  # Create formula
  formula <- as.formula(paste(model_data$target, "~", 
                             paste(model_data$predictors, collapse = " + ")))
  
  # Train model with parameter tuning
  rf_model <- train(
    formula,
    data = model_data$train,
    method = "rf",
    trControl = trainControl(method = "cv", number = 5),
    tuneGrid = expand.grid(mtry = c(2, 3, 4)),
    ntree = 500,
    preProcess = c("center", "scale")
  )
  
  return(rf_model)
}

#' Train Support Vector Machine Model
#' 
#' Trains an SVM model
#' 
#' @param model_data Prepared model data
#' @return Trained SVM model
train_svm_model <- function(model_data) {
  
  # Create formula
  formula <- as.formula(paste(model_data$target, "~", 
                             paste(model_data$predictors, collapse = " + ")))
  
  # Train SVM model
  svm_model <- train(
    formula,
    data = model_data$train,
    method = "svmRadial",
    trControl = trainControl(method = "cv", number = 5),
    tuneLength = 5,
    preProcess = c("center", "scale")
  )
  
  return(svm_model)
}

#' Train Ridge Regression Model
#' 
#' Trains a ridge regression model
#' 
#' @param model_data Prepared model data
#' @return Trained ridge regression model
train_ridge_model <- function(model_data) {
  
  # Create formula
  formula <- as.formula(paste(model_data$target, "~", 
                             paste(model_data$predictors, collapse = " + ")))
  
  # Train ridge regression
  ridge_model <- train(
    formula,
    data = model_data$train,
    method = "ridge",
    trControl = trainControl(method = "cv", number = 5),
    tuneLength = 10,
    preProcess = c("center", "scale")
  )
  
  return(ridge_model)
}

#' Evaluate Models
#' 
#' Evaluates model performance and returns comparison table
#' 
#' @param models List of trained models
#' @param model_data Model data
#' @return Performance comparison table
evaluate_models <- function(models, model_data) {
  
  performance_results <- data.frame()
  
  for(model_name in names(models)) {
    model <- models[[model_name]]
    
    # Make predictions
    predictions <- predict(model, model_data$test)
    actual <- model_data$test[[model_data$target]]
    
    # Calculate metrics
    rmse <- RMSE(predictions, actual)
    mae <- MAE(predictions, actual)
    r_squared <- R2(predictions, actual)
    
    # Store results
    performance_results <- rbind(performance_results, data.frame(
      Model = model_name,
      RMSE = round(rmse, 3),
      MAE = round(mae, 3),
      R_squared = round(r_squared, 3)
    ))
  }
  
  # Sort by R-squared (descending)
  performance_results <- performance_results[order(performance_results$R_squared, 
                                                  decreasing = TRUE), ]
  
  return(performance_results)
}

#' Plot Feature Importance
#' 
#' Plots feature importance for random forest model
#' 
#' @param rf_model Trained random forest model
#' @return Feature importance plot
plot_feature_importance <- function(rf_model) {
  
  # Get variable importance
  importance_df <- varImp(rf_model)$importance
  importance_df$Variable <- rownames(importance_df)
  importance_df <- importance_df[order(importance_df$Overall, decreasing = TRUE), ]
  
  # Create plot
  p <- ggplot(importance_df, aes(x = reorder(Variable, Overall), y = Overall)) +
    geom_col(fill = "steelblue", alpha = 0.7) +
    coord_flip() +
    labs(
      title = "Feature Importance (Random Forest)",
      x = "Variables",
      y = "Importance"
    ) +
    theme_minimal()
  
  return(p)
}

#' Make Predictions
#' 
#' Makes predictions using trained models
#' 
#' @param models List of trained models
#' @param input_values Input values for prediction
#' @return Prediction results
make_predictions <- function(models, input_values) {
  
  # Create input dataframe
  input_df <- as.data.frame(t(input_values))
  
  predictions <- list()
  
  for(model_name in names(models)) {
    model <- models[[model_name]]
    pred <- predict(model, input_df)
    predictions[[model_name]] <- round(pred, 2)
  }
  
  return(predictions)
}

#' Create Prediction Inputs UI
#' 
#' Creates UI elements for prediction inputs
#' 
#' @param predictor_vars List of predictor variables
#' @return UI elements
create_prediction_inputs <- function(predictor_vars) {
  
  input_elements <- lapply(predictor_vars, function(var) {
    column(4,
      numericInput(paste0("pred_", var), 
                  label = var,
                  value = 0,
                  min = 0)
    )
  })
  
  return(fluidRow(input_elements))
}

#' Perform Cross Validation
#' 
#' Performs k-fold cross validation
#' 
#' @param model_data Prepared model data
#' @param k Number of folds
#' @return Cross validation results
perform_cross_validation <- function(model_data, k = 5) {
  
  # Create formula
  formula <- as.formula(paste(model_data$target, "~", 
                             paste(model_data$predictors, collapse = " + ")))
  
  # Set up cross validation
  train_control <- trainControl(method = "cv", number = k)
  
  # Train models with CV
  cv_results <- list()
  
  # Linear regression
  cv_results$lm <- train(formula, data = model_data$full, method = "lm", 
                        trControl = train_control)
  
  # Random forest
  cv_results$rf <- train(formula, data = model_data$full, method = "rf", 
                        trControl = train_control, ntree = 100)
  
  # Compare models
  model_comparison <- resamples(cv_results)
  
  return(list(
    results = cv_results,
    comparison = model_comparison,
    summary = summary(model_comparison)
  ))
}

#' Create Model Diagnostic Plots
#' 
#' Creates diagnostic plots for model evaluation
#' 
#' @param model Trained model
#' @param model_data Model data
#' @return List of diagnostic plots
create_diagnostic_plots <- function(model, model_data) {
  
  # Make predictions
  predictions <- predict(model, model_data$test)
  actual <- model_data$test[[model_data$target]]
  residuals <- actual - predictions
  
  # Residuals vs Fitted
  residuals_plot <- ggplot(data.frame(fitted = predictions, residuals = residuals),
                          aes(x = fitted, y = residuals)) +
    geom_point(alpha = 0.6) +
    geom_smooth(method = "loess", se = FALSE, color = "red") +
    geom_hline(yintercept = 0, linetype = "dashed") +
    labs(title = "Residuals vs Fitted Values",
         x = "Fitted Values",
         y = "Residuals") +
    theme_minimal()
  
  # Q-Q plot
  qq_plot <- ggplot(data.frame(residuals = residuals), aes(sample = residuals)) +
    stat_qq() +
    stat_qq_line(color = "red") +
    labs(title = "Q-Q Plot of Residuals") +
    theme_minimal()
  
  # Predicted vs Actual
  pred_actual_plot <- ggplot(data.frame(actual = actual, predicted = predictions),
                            aes(x = actual, y = predicted)) +
    geom_point(alpha = 0.6) +
    geom_abline(intercept = 0, slope = 1, color = "red", linetype = "dashed") +
    labs(title = "Predicted vs Actual Values",
         x = "Actual Values",
         y = "Predicted Values") +
    theme_minimal()
  
  return(list(
    residuals = residuals_plot,
    qq = qq_plot,
    pred_actual = pred_actual_plot
  ))
}

#' Perform Statistical Tests
#' 
#' Performs statistical tests comparing countries
#' 
#' @param data WDI dataset
#' @param countries Selected countries
#' @param indicators Selected indicators
#' @return Statistical test results
perform_statistical_tests <- function(data, countries, indicators) {
  
  results <- list()
  
  for(indicator in indicators) {
    # Filter data for selected countries
    country_data <- data %>%
      filter(Country %in% countries) %>%
      select(Country, all_of(indicator)) %>%
      na.omit()
    
    if(length(countries) == 2 && nrow(country_data) > 0) {
      # T-test for two countries
      country1_data <- country_data[country_data$Country == countries[1], indicator]
      country2_data <- country_data[country_data$Country == countries[2], indicator]
      
      if(length(country1_data) > 0 && length(country2_data) > 0) {
        t_test <- t.test(country1_data, country2_data)
        
        results[[indicator]] <- list(
          test = "T-test",
          statistic = round(t_test$statistic, 4),
          p_value = round(t_test$p.value, 4),
          significant = t_test$p.value < 0.05
        )
      }
    } else if(length(countries) > 2) {
      # ANOVA for multiple countries
      anova_result <- aov(as.formula(paste(indicator, "~ Country")), 
                         data = country_data)
      anova_summary <- summary(anova_result)
      
      results[[indicator]] <- list(
        test = "ANOVA",
        f_statistic = round(anova_summary[[1]]$F[1], 4),
        p_value = round(anova_summary[[1]]$Pr[1], 4),
        significant = anova_summary[[1]]$Pr[1] < 0.05
      )
    }
  }
  
  return(results)
}
'''

with open('utils/ml_models.R', 'w') as f:
    f.write(ml_models_content)

print("Created machine learning models utility file")