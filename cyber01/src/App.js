import { useState } from 'react';


function Square({ value, onSquareClick }) {
  return <button className="square" onClick={onSquareClick}>{value}</button>;
}


export default function Board() {
  const [squares, setSquares] = useState(Array(9).fill(null));
  const [xIsNext, setXIsNext] = useState(true);

  function GestisciClick(pos) {
    if (nextSquares[pos]) {
      return;
    }
    const nextSquares = squares.slice();
    
    if (xIsNext) {
      nextSquares[pos] = "X";
    } else {
      nextSquares[pos] = "O";
    }
    setSquares(nextSquares);
    setXIsNext(!xIsNext);
  }

  return (
    <>
      <div className="board-row">
        <Square value={squares[0]} onSquareClick={() => GestisciClick(0)} />
        <Square value={squares[1]} onSquareClick={() => GestisciClick(1)} />
        <Square value={squares[2]} onSquareClick={() => GestisciClick(2)} />
      </div>
      <div className="board-row">
        <Square value={squares[3]} onSquareClick={() => GestisciClick(3)} />
        <Square value={squares[4]} onSquareClick={() => GestisciClick(4)} />
        <Square value={squares[5]} onSquareClick={() => GestisciClick(5)} />
      </div>
      <div className="board-row">
        <Square value={squares[6]} onSquareClick={() => GestisciClick(6)} />
        <Square value={squares[7]} onSquareClick={() => GestisciClick(7)} />
        <Square value={squares[8]} onSquareClick={() => GestisciClick(8)} />
      </div>
    </>
  );
}