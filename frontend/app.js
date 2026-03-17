const API_URL = 'http://127.0.0.1:8000/api/resorts/';

// ======================
// Загрузка курортов
// ======================

async function fetchResorts(params = '') {

    let cleanParams = params.startsWith('?') ? params.substring(1) : params;

    const url = `${API_URL}${cleanParams ? '?' + cleanParams : ''}`;

    console.log("Запрос:", url);

    try {

        const response = await fetch(url);
        const data = await response.json();

        displayResorts(data);

    } catch (error) {

        console.error('Ошибка загрузки:', error);

    }
}


// ======================
// Отображение карточек
// ======================

function displayResorts(items) {

    const grid = document.getElementById('resortGrid');
    if (!grid) return;

    grid.innerHTML = '';

    if (items.length === 0) {

        grid.innerHTML =
        '<p style="color:#94a3b8;text-align:center;width:100%">Ничего не найдено...</p>';

        return;

    }

    grid.innerHTML = items.map(item => `

        <div class="card">

            <img src="${item.main_image || 'https://via.placeholder.com/500x300'}" 
            class="card-img" alt="${item.title}">

            <div class="card-content">

                <small style="color:#38bdf8">
                ${item.category_name || 'Отель'}
                </small>

                <h3 style="margin:10px 0">
                ${item.title}
                </h3>

                <p style="color:#94a3b8;font-size:0.9rem">
                📍 ${item.region_name || 'Кыргызстан'}
                </p>

                <div style="display:flex;justify-content:space-between;
                align-items:center;margin-top:15px;">

                    <span style="font-weight:bold;color:#fff">
                    ${item.price_per_night} сом
                    </span>

                    <button onclick="openBooking('${item.title}')"
                    class="filter-btn active"
                    style="padding:5px 15px;">
                    Бронь
                    </button>

                </div>

            </div>

        </div>

    `).join('');

}


// ======================
// Поиск
// ======================

document.getElementById('searchInput')?.addEventListener('input', (e) => {

    const value = e.target.value;

    fetchResorts(`title__icontains=${value}`);

});


// ======================
// Фильтр категорий
// ======================

function filterResorts(category, clickedButton) {

    const buttons = document.querySelectorAll('.filter-btn');

    buttons.forEach(btn => btn.classList.remove('active'));

    if (clickedButton) {
        clickedButton.classList.add('active');
    }

    if (category === 'all') {

        fetchResorts('');

    } else {

        fetchResorts(`category__slug=${category}`);

    }

}


// ======================
// Модальное окно
// ======================

function openBooking(resortName) {

    const modal = document.getElementById('bookingModal');
    const title = document.getElementById('modalResortTitle');

    if (modal && title) {

        modal.style.display = 'flex';
        title.innerText = resortName;

    }

}

function closeBooking() {

    const modal = document.getElementById('bookingModal');
    if (modal) modal.style.display = 'none';

}


// ======================
// Отправка брони
// ======================

async function submitBooking(event) {

    event.preventDefault();

    const name = document.getElementById('userNameInput').value.trim();
    const phone = document.getElementById('userPhoneInput').value.trim();
    const date = document.getElementById('bookingDateInput').value;
    const resortTitle = document.getElementById('modalResortTitle').innerText;

    if (!name || !phone || !date) {

        alert("Заполните все поля");
        return;

    }

    const data = {

        resort_name: resortTitle,
        user_name: name,
        user_phone: phone,
        booking_date: date

    };

    try {

        const response = await fetch(
            'http://127.0.0.1:8000/api/bookings/',
            {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            }
        );

        if (response.ok) {

            alert("Бронь создана! Ждём вас " + date);

            closeBooking();

        } else {

            alert("Ошибка сервера");

        }

    } catch (error) {

        console.error("Ошибка:", error);

    }

}


// ======================
// Sidebar меню
// ======================

document.addEventListener('DOMContentLoaded', function () {

    const sidebar = document.getElementById('sidebar');
    const menuBtn = document.querySelector('.menu-btn');
    const mainContent = document.querySelector('.main-content');

    if (menuBtn && sidebar) {

        menuBtn.addEventListener('click', function () {

            sidebar.classList.toggle('active');
            menuBtn.classList.toggle('active');

            if (mainContent) {
                mainContent.classList.toggle('shift');
            }

        });

    }

});


// ======================
// Стартовая загрузка
// ======================

window.onload = () => {

    fetchResorts('');

};