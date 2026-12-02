import { useEffect, useState } from "react";
const API_URL = "http://127.0.0.1:8000";
type Product = {
  name: string;
  price : number;
  stock: number;
  article: string;
  currencey: string | null;
  brand: string | null;
  section: string | null;
};

type SearchResponse = {
  items: Product[];
  total: number;
  limit: number;
  offset: number;
}

function App() {
  const [query, setQuery] = useState("");
  const [result, setResult] = useState<SearchResponse | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(()=> {
    const timer = setTimeout(() => {
      const params = new URLSearchParams({
        q: query,
        limit: "20",
      });
      fetch(`${API_URL}/products?${params.toString()}`)
        .then((response) => {
          if(!response.ok) {
            throw new Error(`HTTP error! ${response.status}`);
          }
          return response.json() as Promise<SearchResponse>; 
    })
       .then((data)=>{
        setResult(data);
        setError(null);
       })
       .catch((error : Error) => {
         setError(error.message);
       });

    }, 300);
    return () => clearTimeout(timer);
}, [query]);
 
  return (
    <main>
       <h1>Склад</h1>
       <input
       type="search"
       placeholder="Название, бренд, артикул или раздел"
        value={query}
        onChange={(event)=> setQuery(event.target.value)}
       />
       {error && <p style={{color: "red"}}>Ошибка: {error}</p>}

       {result && (
        <>
         <p>
            Найдено: {result.total}, показано {result.items.length}
          </p>
           <table>
            <thead>
              <tr>
                <th>Артикул</th>
                <th>Название</th>
                <th>Бренд</th>
                <th>Раздел</th>
                <th>Цена</th>
                <th>Остаток</th>
              </tr>
            </thead>
             <tbody>
            {result.items.map((item) => (
                <tr key={item.article}>
                  <td>{item.article}</td>
                  <td>{item.name}</td>
                  <td>{item.brand}</td>
                  <td>{item.section}</td>
                  <td>
                    {item.price} {item.currency}
                  </td>
                  <td>{item.stock}</td>
                </tr>
              ))}
             </tbody>
            </table>
        </>
       )}
    </main>
  );
}

export default App;