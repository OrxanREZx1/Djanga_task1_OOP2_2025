# 🚗 Rent A Car

A modern car rental web application built with Django. Browse available vehicles, view details, and book your perfect ride.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Django](https://img.shields.io/badge/Django-4.2+-green.svg)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple.svg)

## ✨ Features

- **Car Catalog** - Browse all available cars with images, models, and daily rates
- **Car Details** - View detailed information about each vehicle
- **Online Booking** - Book cars with date selection and automatic pricing
- **Availability Check** - Smart validation prevents double-booking
- **Admin Panel** - Full Django admin interface for managing cars and bookings
- **Responsive Design** - Mobile-friendly UI with Bootstrap 5

## 📁 Project Structure

```
rentacar_project/
├── backend/
│   ├── manage.py
│   ├── requirements.txt
│   ├── db.sqlite3
│   ├── rentacar/              # Django project settings
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── rentals/               # Main app
│   │   ├── models.py          # Car & Booking models
│   │   ├── views.py           # View functions
│   │   ├── forms.py           # Booking form
│   │   ├── admin.py           # Admin configuration
│   │   └── urls.py            # URL routing
│   ├── templates/             # HTML templates
│   │   ├── base.html
│   │   └── rentals/
│   │       ├── car_list.html
│   │       ├── car_detail.html
│   │       ├── booking_create.html
│   │       └── booking_success.html
│   ├── static/                # Static files (CSS, JS)
│   └── media/                 # User uploads (car images)
└── README.md
```

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd rentacar_project
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create a superuser** (for admin access)
   ```bash
   python manage.py createsuperuser
   ```

6. **Start the development server**
   ```bash
   python manage.py runserver
   ```

7. **Open your browser**
   - Main site: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## 📖 Usage

### Adding Cars

1. Log in to the admin panel at `/admin/`
2. Click on **Cars** → **Add Car**
3. Fill in the details:
   - Make (e.g., Toyota)
   - Model (e.g., Camry)
   - Year
   - Daily rate
   - Plate number
   - Image (optional)
4. Save the car

### Making a Booking

1. Browse available cars on the homepage
2. Click **View** to see car details
3. Click **Book this car**
4. Enter your name, email, and desired dates
5. Submit the booking

## 🗄️ Models

### Car
| Field | Type | Description |
|-------|------|-------------|
| make | CharField | Car manufacturer |
| model | CharField | Car model name |
| year | PositiveIntegerField | Manufacturing year |
| daily_rate | DecimalField | Price per day |
| plate_number | CharField | Unique plate number |
| image | ImageField | Car photo (optional) |

### Booking
| Field | Type | Description |
|-------|------|-------------|
| car | ForeignKey | Related car |
| customer_name | CharField | Customer's name |
| customer_email | EmailField | Customer's email |
| start_date | DateField | Rental start date |
| end_date | DateField | Rental end date |
| total_price | DecimalField | Calculated total |
| status | CharField | PENDING/CONFIRMED/CANCELLED |

## 🔧 Configuration

Key settings in `backend/rentacar/settings.py`:

| Setting | Default | Description |
|---------|---------|-------------|
| `DEBUG` | `True` | Debug mode (disable in production) |
| `TIME_ZONE` | `Asia/Baku` | Application timezone |
| `MEDIA_URL` | `/media/` | URL prefix for uploads |
| `STATIC_URL` | `/static/` | URL prefix for static files |

## 🛠️ Tech Stack

- **Backend**: Django 4.2+
- **Database**: SQLite (default)
- **Frontend**: HTML5, Bootstrap 5
- **Image Processing**: Pillow

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Contributing

Contributions are welcome! Feel free to:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

Made with ❤️ using Django

