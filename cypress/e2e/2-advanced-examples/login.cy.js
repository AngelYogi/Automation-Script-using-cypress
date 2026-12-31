/// <reference types="cypress" />

context('login', () => {
    beforeEach(() => {
        cy.visit('https://qa.veel.dev/users/auth?country=NP')
    })


it ('.type() - type into a DOM element', () => {
    //cy.get('#auth-input-email').type('fake@gmail.com')
    //cy.get('#auth-input-email').should('have.value', 'fake@gmail.com')

    //cy.get('#auth-input-email').type('{alt}{option}')
    //cy.get('#auth-input-email').type('{shift}{command}')
    //cy.get('#auth-input-email').type('c')
    //cy.get('#auth-input-email').type('a')
    //cy.get('#auth-input-email').type('{backspace}')
    //cy.get('#auth-input-email').type('{caps}')
    //cy.get('#auth-input-email').type('a')

    cy.get('#auth-input-email').type('bepadow530@nspremium.com', {delay: 100})
    cy.get('#auth-input-email').should('have.value', 'bepadow530@nspremium.com')

    cy.get('[data-testid="auth-button-continue"]').click()


})





}










)