document.addEventListener('DOMContentLoaded', () => {
  const passwordField = document.getElementById('password');
  const toggleButton = document.querySelector('.toggle-password');
  const loginButton = document.getElementById('loginButton');
  const form = document.querySelector('form');

  if (toggleButton && passwordField) {
    toggleButton.addEventListener('click', () => {
      const isHidden = passwordField.type === 'password';
      passwordField.type = isHidden ? 'text' : 'password';
      const icon = toggleButton.querySelector('i');
      icon.className = isHidden ? 'bi bi-eye-slash' : 'bi bi-eye';
      toggleButton.setAttribute('aria-label', isHidden ? 'Hide password' : 'Show password');
    });
  }

  if (loginButton && form) {
    form.addEventListener('submit', () => {
      const text = loginButton.querySelector('.button-text');
      const spinner = loginButton.querySelector('.spinner-border');
      if (text) text.classList.add('d-none');
      if (spinner) spinner.classList.remove('d-none');
      loginButton.disabled = true;
    });
  }

  const toastElms = document.querySelectorAll('.toast');
  toastElms.forEach((toast) => {
    setTimeout(() => {
      toast.classList.remove('show');
    }, 4000);
  });
});
