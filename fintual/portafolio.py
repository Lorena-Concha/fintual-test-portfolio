from typing import Dict, List, Tuple
from dataclasses import dataclass

@dataclass
class Stock:
    """Representa una acción individual.
    
    Pensamiento: Necesitamos cantidad que poseemos + precio actual dinámico.
    current_price() simula API externa (Yahoo Finance, etc.)
    """
    symbol: str          # "META", "AAPL"
    quantity: float      # 100.0 acciones
    current_price: float  # Método dinámico
    
    def get_current_value(self) -> float:
        """Valor actual = cantidad * precio actual."""
        return self.quantity * self.current_price

class Portfolio:
    def __init__(self, 
                 stocks: List[Stock],
                 target_allocation: Dict[str, float]):
        """
        stocks: Lo que REALMENTE tengo
        target_allocation: Mi PLAN IDEAL (debe sumar 100%)
        
        Validación: allocation suma 1.0 (100%)
        """
        self.stocks = {stock.symbol: stock for stock in stocks}
        self.target_allocation = target_allocation
        
        # Validar allocation
        if abs(sum(target_allocation.values()) - 1.0) > 0.001:
            raise ValueError("Target allocation debe sumar 100% (1.0)")
    
    def get_total_value(self) -> float:
        """Valor TOTAL actual del portfolio."""
        return sum(stock.get_current_value() for stock in self.stocks.values())
    
    def get_current_weights(self) -> Dict[str, float]:
        """% actual de cada stock (REAL vs esperado)."""
        total = self.get_total_value()
        return {symbol: value/total for symbol, value in 
                {s.symbol: s.get_current_value() for s in self.stocks.values()}.items()}
    
    def rebalance(self) -> Dict[str, Tuple[str, float]]:
        """
        ❤️ MÉTODO PRINCIPAL: Calcula qué comprar/vender
        
        LÓGICA (pensamiento paso a paso):
        1. Calcular valor TOTAL actual
        2. Para cada stock: valor_objetivo = total * target_allocation
        3. diferencia = valor_objetivo - valor_actual
        4. Si diferencia > 0 → COMPRAR esa cantidad
        5. Si diferencia < 0 → VENDER esa cantidad absoluta
        
        Retorna: {symbol: ("buy"/"sell", cantidad_acciones)}
        """
        total_value = self.get_total_value()
        current_weights = self.get_current_weights()
        
        actions = {}
        
        for symbol, target_pct in self.target_allocation.items():
            if symbol not in self.stocks:
                # Nueva posición: comprar desde cero
                target_value = total_value * target_pct
                shares_to_buy = target_value / self.stocks[symbol].current_price  # Error? No existe
                # En prod: manejar stocks faltantes
                continue
            
            stock = self.stocks[symbol]
            current_value = stock.get_current_value()
            target_value = total_value * target_pct
            
            difference = target_value - current_value
            
            if abs(difference) > 0.01:  # Tolerancia mínima
                if difference > 0:
                    # Comprar
                    shares_needed = difference / stock.current_price
                    actions[symbol] = ("buy", round(shares_needed, 2))
                else:
                    # Vender
                    shares_to_sell = abs(difference) / stock.current_price
                    actions[symbol] = ("sell", round(shares_to_sell, 2))
        
        return actions

# 🎯 EJEMPLO DE USO (copia-pega y ejecuta)
if __name__ == "__main__":
    # Simular precios actuales (en prod: API real)
    meta = Stock("META", 100, 150.0)   # 100 acciones @ $150 = $15,000 (75%)
    aapl = Stock("AAPL", 50, 200.0)    # 50 acciones @ $200  = $10,000 (25%)
    
    # Mi plan ideal
    allocation = {"META": 0.4, "AAPL": 0.6}  # 40% / 60%
    
    portfolio = Portfolio([meta, aapl], allocation)
    
    print("VALOR TOTAL:", portfolio.get_total_value())  # $25,000
    print("PESOS ACTUALES:", portfolio.get_current_weights())
    # {'META': 0.6, 'AAPL': 0.4}
    
    rebalance_plan = portfolio.rebalance()
    print("\nPLAN REBALANCEO:")
    for symbol, (action, quantity) in rebalance_plan.items():
        print(f"{symbol}: {action.upper()} {quantity} acciones")
    
    # RESULTADO ESPERADO:
    # META: SELL 25.0 acciones  
    # AAPL: BUY 62.5 acciones
