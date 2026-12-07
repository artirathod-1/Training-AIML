use("ecommerce");

//db.products.updateOne({ name: "Wireless Mouse" }, { $set: { price: 899 } });

db.products.updateMany(
  { name: "Wireless Mouse" },
  { $set: { price: 899 } },
  { $inc: { stock: 10 } },
);
