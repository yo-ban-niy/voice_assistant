const form = document.getElementById('calc-form');
const clearButton = document.getElementById('clear-btn');
const resultField = document.getElementById('result');
const errorField = document.getElementById('error');

function calculate(a, b, operation) {
  switch (operation) {
    case '+':
      return a + b;
    case '-':
      return a - b;
    case '*':
      return a * b;
    case '/':
      if (b === 0) {
        throw new Error('Деление на ноль запрещено');
      }
      return a / b;
    default:
      throw new Error(`Неизвестная операция: ${operation}`);
  }
}

form.addEventListener('submit', (event) => {
  event.preventDefault();
  errorField.textContent = '';

  const a = Number(document.getElementById('num-a').value);
  const b = Number(document.getElementById('num-b').value);
  const operation = document.getElementById('operation').value;

  try {
    const result = calculate(a, b, operation);
    resultField.textContent = String(result);
  } catch (error) {
    resultField.textContent = '—';
    errorField.textContent = error.message;
  }
});

clearButton.addEventListener('click', () => {
  form.reset();
  resultField.textContent = '—';
  errorField.textContent = '';
});
