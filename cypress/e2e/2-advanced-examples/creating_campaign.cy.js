/// <reference types="cypress"/>

Cypress.on('uncaught:exception', (err) => {
  if (err.message.includes('Minified React error #418')) {
    return false
  }
})

context('creating_Campaign', () => {
  beforeEach(() => {
    cy.viewport(1280, 800)
    cy.visit('https://qa.veel.dev/users/auth?country=NP')
  })

  it('creating_campaign_happyflow', () => {
    // 1. Login
    cy.get('#auth-input-email').type('bepadow530@nspremium.com', { delay: 100 })
    cy.get('#auth-input-email').should('have.value', 'bepadow530@nspremium.com')
    cy.get('[data-testid="auth-button-continue"]').click()

    cy.get('#login-input-password').type('Test@123', { delay: 100 })
    cy.get('[data-testid="login-button-submit"]').click()

    // 2. Verify dashboard loaded
    cy.url().should('include', '/campaigns/dashboard')

    // 3. Click Creator's Campaign button
    cy.contains('[data-testid="collapsed-nav-flyout-trigger"]', "Creator's Campaign")
      .should('be.visible')
      .click()
  })
})
