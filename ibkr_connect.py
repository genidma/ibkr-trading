from ib_insync import IB, Stock

# Connect to IBKR
ib = IB()
ib.connect('127.0.0.1', 7497, clientId=1)  # Use 7496 for live, 7497 for paper

# Example: Get AAPL data
contract = Stock('AAPL', 'SMART', 'USD')
ib.reqMktData(contract, '', False, False)
ib.sleep(5)
print(contract)

ib.disconnect()