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

    cy.get('#auth-input-email').type('bepadow530@nspremium.com', {delay: 100}) //delays each step for 100 ms
    cy.get('#auth-input-email').should('have.value', 'bepadow530@nspremium.com')

    cy.get('[data-testid="auth-button-continue"]').click()
    cy.wait(2000)

    
    // for password
    cy.get('#login-input-password').type('Test@123', {delay: 100})
    cy.get('[data-testid="login-button-submit"]').click()
    cy.wait(4000)
    cy.url().should('include', '/campaigns/dashboard')
    
    
})

//negetive test cases for login

it('.negetiveCase() - Negetive cases', () => {

    cy.get('#auth-input-email').type('bepadow5300@nspremium.com', {delay: 100})
    cy.get('#auth-input-email').should('have.value', 'bepadow5300@nspremium.com')

    cy.get('[data-testid="auth-button-continue"]').click()

    //throws to sign in page
    cy.contains('Sign Up as a Business').should('be.visible')

})

it('.negetiveCase for passwords', ()=> {

    cy.get('#auth-input-email').type('bepadow530@nspremium.com', {delay: 100})
    cy.get('#auth-input-email').should('have.value', 'bepadow530@nspremium.com')

    cy.get('[data-testid="auth-button-continue"]').click()
    cy.wait(3000)

    
    // for password negetive cases using incorrect password
    cy.get('#login-input-password').type('Test@1234', {delay: 100})
    cy.get('[data-testid="login-button-submit"]').click()
    cy.wait(4000)
    cy.url().should('not.include', '/campaigns/dashboard')

    //clearing the written test 
    cy.get('#login-input-password').type('{selectall}{backspace}')

    
    //using no capslock
    cy.get('#login-input-password').type('test@123', {delay:100})
    cy.get('[data-testid="login-button-submit"]').click()
    cy.wait(4000)
    cy.url().should('not.include', '/campaigns/dashboard')

    //clearing the written test 
    cy.get('#login-input-password').type('{selectall}{backspace}')

    //using space
    cy.get('#login-input-password').type('test @123', {delay:100})
    cy.get('[data-testid="login-button-submit"]').click()
    cy.wait(4000)
    cy.url().should('not.include', '/campaigns/dashboard')

    //clearing the written test 
    cy.get('#login-input-password').type('{selectall}{backspace}')


    //using no symbol or special charecter
    cy.get('#login-input-password').type('test123', {delay:100})
    cy.get('[data-testid="login-button-submit"]').click()
    cy.wait(4000)
    cy.url().should('not.include', '/campaigns/dashboard')

     //clearing the written test 
    cy.get('#login-input-password').type('{selectall}{backspace}')

    //trying to login without password
 
    cy.get('[data-testid="login-button-submit"]').click()
    cy.wait(4000)
    cy.contains('Please enter your password').should('be.visible')




})




}










)