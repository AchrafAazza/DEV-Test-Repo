from app import create_app


if __name__ == '__main__':
    app = create_app()
    print("🚀 Python API running on http://localhost:5000")
    print("📚 Available endpoints:")
    print("   - GET /api/users")
    print("   - GET /api/users/<id>")
    print("   - GET /api/products")
    print("   - GET /api/products/<id>")
    app.run(debug=True, host='localhost', port=5000)
