<?php
header('Content-Type: application/json');

$request = $_GET['endpoint'] ?? '';

switch ($request) {
    case 'users':
        $users = [
            ['id' => 1, 'name' => 'Student 1', 'role' => 'Developer'],
            ['id' => 2, 'name' => 'Student 2', 'role' => 'Developer']
        ];
        echo json_encode($users);
        break;

    case 'products':
        $products = [
            ['id' => 1, 'name' => 'Product A', 'price' => 29.99],
            ['id' => 2, 'name' => 'Product B', 'price' => 49.99]
        ];
        echo json_encode($products);
        break;

    default:
        $response = [
            'status' => 'success',
            'message' => 'PHP API is running',
            'endpoints' => [
                '/?endpoint=users',
                '/?endpoint=products'
            ]
        ];
        echo json_encode($response);
}
?>
