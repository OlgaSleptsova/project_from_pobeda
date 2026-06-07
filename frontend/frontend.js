

// 1. Получаем ссылку на tbody
const tbody = document.getElementById('content');



// 2. Делаем запрос к серверу
fetch('http://127.0.0.1:5000/users')
    .then(response => response.json()) // Превращаем ответ в JSON
    .then(data => {
       
        
        // 3. Перебираем полученные данные
        data.forEach(item => {
          const table = document.createElement('tbody')
          
            // Генерируем HTML-строку для каждого объекта
           table.innerHTML = `
                <tr>
                    <td class = 'col border border-dark modal is-hidden'>${item.id}</td>
                    <td class = 'col border border-dark name' style="width: 150px ">${item.name}</td>
                    
                </tr>
            `;
            tbody.appendChild(table)
        });
        
        
    })
    .catch(error => console.error('Ошибка загрузки данных:', error));




    //По клику на пользователя показывает детальную информацию о нем в модальном окне

const modal = document.getElementById('myModal');
const modalText = document.getElementById('modalText');
async function fetchData(URL) {
  try {
    const response = await fetch(URL);
    if (!response.ok) throw new Error('Ошибка');
    const data = await response.json();
    modalText.textContent = `id:${data.id};name: ${data.name};
     email: ${data.e_mail}`
     } catch (error) { console.error(error); }
}

tbody.addEventListener('click', (event) => {
     const ghj = event.target
  
  modal.classList.remove('is-hidden');
  modal.classList.remove('modal');
  const t = ghj.previousElementSibling
  const id = t.textContent
  fetchData(`http://127.0.0.1:5000/users/${id}`)

  })
    



// Загрузка данных на сервер

const form = document.getElementById('myForm');
const resultDiv = document.getElementById('result');

form.addEventListener('submit', function(event) {
    event.preventDefault(); // Предотвращаем перезагрузку страницы

    // Собираем данные из формы
    const formData = new FormData(form);
    const data = Object.fromEntries(formData.entries());
    const row = tbody.insertRow(-1);
    row.innerHTML =`<td class = 'col border border-dark modal is-hidden'>${data.id}</td>
                    <td class = 'col border border-dark name' style="width: 150px;">${data.name}</td>`
    console.log(data)
    console.log(row)

    // Отправляем данные методом fetch
    fetch('http://127.0.0.1:5000/add', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json' // Указываем формат отправки
        },
        body: JSON.stringify(data) // Превращаем объект JS в строку JSON
    })
    .then(response => {
        if (!response.ok) {
            throw new Error(`Ошибка сервера: ${response.status}`);
        }
        return response.json(); // Ожидаем ответ от сервера в формате JSON
    })
    .then(result => {
        resultDiv.textContent = 'Данные успешно отправлены: ' + JSON.stringify(result);
    })
    .catch(error => {
        resultDiv.textContent = 'Ошибка: ' + error.message;
    });
});

