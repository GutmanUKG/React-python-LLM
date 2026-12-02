import { useEffect, useState } from "react";
const API_URL = "http://127.0.0.1:8000";
type Product = {
  name: string;
  price : number;
  stock: number;
  article: string;
  currencey?: string;
  brand?: string;
  section: string;
};

function App() {
  const [product, setProduct] = useState<Product | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetch(`${API_URL}/products/FAN-120`)
      .then((response) =>{
        if(!response.ok) {
          throw new Error(`HTTP ${response.status}`)
        }
        return response.json() as Promise<Product>
      })
      .then(setProduct)
      .catch((error:Error) => setError(error.message));
  }, []);
  if(error) {
    return <p>Ошибка : {error} </p>;
  }
  if(!product) {
    return <p>Загрузка...</p>;
  }

  return (
    <main>
      <h1>{product.name}</h1>
      <p>Артикул : {product.article}</p>
      <p>Цена : {product.price} {product.currencey}</p>
      <p>Остаток : {product.stock} шт.</p>
    </main>
  )
}

export default App;