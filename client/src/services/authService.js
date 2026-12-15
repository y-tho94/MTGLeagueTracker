// Mock authentication service - in a real app this would make actual HTTP requests

const mockUser = {
  id: 'mock-user-id',
  username: 'Mock User',
  discordId: '1234567890',
  email: 'user@example.com'
};

export const authService = {
  // Simulate Discord login
  async discordLogin() {
    // In a real implementation, this would:
    // 1. Redirect to Discord OAuth endpoint
    // 2. Handle the callback from Discord
    // 3. Exchange authorization code for access token
    // 4. Get user info from Discord API
    
    return new Promise((resolve) => {
      setTimeout(() => {
        // This would be the actual response from Discord OAuth
        const mockResponse = {
          token: 'mock-discord-token-' + Date.now(),
          user: mockUser
        };
        
        resolve(mockResponse);
      }, 500);
    });
  },

  // Simulate guest login
  async guestLogin() {
    return new Promise((resolve) => {
      setTimeout(() => {
        const mockResponse = {
          token: 'mock-guest-token-' + Date.now(),
          user: {
            id: 'guest-user-id',
            username: 'Guest User',
            discordId: null,
            email: null
          }
        };
        
        resolve(mockResponse);
      }, 500);
    });
  },

  // Simulate logout
  async logout() {
    return new Promise((resolve) => {
      setTimeout(() => {
        resolve({ success: true });
      }, 300);
    });
  }
};