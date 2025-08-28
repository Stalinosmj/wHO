
# Package Installation Script for WDI Analysis Project
# Run this script to install all required packages

# Core Shiny packages
install.packages(c(
  "shiny",
  "shinydashboard", 
  "DT",
  "shinyWidgets",
  "shinycssloaders"
))

# Visualization packages
install.packages(c(
  "plotly",
  "leaflet",
  "ggplot2",
  "corrplot",
  "VIM",
  "RColorBrewer"
))

# Data manipulation packages
install.packages(c(
  "dplyr",
  "tidyr",
  "readr",
  "stringr",
  "lubridate"
))

# Machine learning packages
install.packages(c(
  "caret",
  "randomForest",
  "e1071",
  "glmnet",
  "rpart",
  "rpart.plot"
))

# Statistical analysis packages
install.packages(c(
  "mice",
  "VIM",
  "psych",
  "car"
))

# Reporting packages
install.packages(c(
  "knitr",
  "rmarkdown",
  "tinytex"
))

# Additional utility packages
install.packages(c(
  "scales",
  "viridis",
  "here",
  "config"
))

cat("All packages installed successfully!\n")
cat("You can now run the Shiny application with: shiny::runApp('app.R')\n")
