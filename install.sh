#!/bin/bash

# Advanced Projects - Quick Installation Script
# Run this script to install and setup Advanced Projects on your ERPNext site

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Default site name - CHANGE THIS to your actual site
SITE_NAME="zain.conanacademy.com"
BENCH_DIR="/home/zalloum/frappe-bench-env/frappe-bench"

# Functions
print_header() {
    echo -e "${BLUE}================================================${NC}"
    echo -e "${BLUE}  Advanced Projects - Installation Script${NC}"
    echo -e "${BLUE}================================================${NC}"
    echo ""
}

print_success() {
    echo -e "${GREEN}✓${NC} $1"
}

print_error() {
    echo -e "${RED}✗${NC} $1"
}

print_info() {
    echo -e "${YELLOW}ℹ${NC} $1"
}

print_step() {
    echo -e "\n${BLUE}➤${NC} $1"
}

# Check if running from correct directory
check_directory() {
    if [ ! -d "$BENCH_DIR" ]; then
        print_error "Bench directory not found: $BENCH_DIR"
        print_info "Please edit this script and set the correct BENCH_DIR"
        exit 1
    fi
    
    if [ ! -d "$BENCH_DIR/apps/advanced_projects" ]; then
        print_error "Advanced Projects app not found in $BENCH_DIR/apps/"
        exit 1
    fi
    
    print_success "Found Advanced Projects app"
}

# Check if site exists
check_site() {
    if [ ! -d "$BENCH_DIR/sites/$SITE_NAME" ]; then
        print_error "Site not found: $SITE_NAME"
        print_info "Available sites:"
        ls -1 "$BENCH_DIR/sites" | grep -v "assets\|common_site_config.json\|apps.txt"
        print_info "Please edit this script and set the correct SITE_NAME"
        exit 1
    fi
    
    print_success "Found site: $SITE_NAME"
}

# Main installation
main() {
    print_header
    
    print_step "Step 1: Checking environment..."
    check_directory
    check_site
    
    # Change to bench directory
    cd "$BENCH_DIR" || exit 1
    print_success "Changed to bench directory"
    
    print_step "Step 2: Installing Advanced Projects app..."
    if bench --site "$SITE_NAME" install-app advanced_projects; then
        print_success "App installed successfully"
    else
        print_error "Failed to install app"
        print_info "The app might already be installed. Continuing..."
    fi
    
    print_step "Step 3: Running database migrations..."
    if bench --site "$SITE_NAME" migrate; then
        print_success "Migrations completed"
    else
        print_error "Migration failed"
        exit 1
    fi
    
    print_step "Step 4: Clearing cache..."
    if bench --site "$SITE_NAME" clear-cache; then
        print_success "Cache cleared"
    else
        print_error "Failed to clear cache"
        exit 1
    fi
    
    print_step "Step 5: Building assets..."
    print_info "This may take a few minutes..."
    if bench build --app advanced_projects; then
        print_success "Assets built successfully"
    else
        print_error "Asset build failed"
        exit 1
    fi
    
    print_step "Step 6: Restarting services..."
    if bench restart; then
        print_success "Services restarted"
    else
        print_error "Failed to restart services"
        print_info "You may need to restart manually"
    fi
    
    # Success message
    echo ""
    echo -e "${GREEN}================================================${NC}"
    echo -e "${GREEN}  ✓ Installation Complete!${NC}"
    echo -e "${GREEN}================================================${NC}"
    echo ""
    print_info "Next Steps:"
    echo "  1. Open your browser and navigate to:"
    echo -e "     ${BLUE}http://$SITE_NAME${NC}"
    echo "  2. Login with your credentials"
    echo "  3. Find 'Advanced Projects' in the module list"
    echo "  4. Complete the methodology wizard on first launch"
    echo ""
    print_info "Documentation:"
    echo "  - Installation Guide: apps/advanced_projects/INSTALLATION_GUIDE.md"
    echo "  - Quick Commands: apps/advanced_projects/COMMANDS.md"
    echo "  - Architecture: apps/advanced_projects/ARCHITECTURE.md"
    echo ""
    print_info "Verification:"
    echo "  Run this command to verify installation:"
    echo -e "  ${YELLOW}bench --site $SITE_NAME console${NC}"
    echo "  Then type:"
    echo -e "  ${YELLOW}print('advanced_projects' in frappe.get_installed_apps())${NC}"
    echo ""
}

# Run main function
main

# Exit successfully
exit 0
