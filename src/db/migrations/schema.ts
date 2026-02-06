import { pgTable, foreignKey, pgEnum, text, timestamp, unique, serial, varchar, json, integer, numeric, primaryKey } from "drizzle-orm/pg-core"
  import { sql } from "drizzle-orm"

export const userRole = pgEnum("user_role", ['vendor', 'smes', 'admin', 'user'])


export const session = pgTable("session", {
	sessionToken: text("sessionToken").primaryKey().notNull(),
	userId: text("userId").notNull().references(() => user.id, { onDelete: "cascade" } ),
	expires: timestamp("expires", { mode: 'string' }).notNull(),
});

export const brand = pgTable("brand", {
	id: serial("id").primaryKey().notNull(),
	name: varchar("name", { length: 32 }).notNull(),
},
(table) => {
	return {
		brandNameUnique: unique("brand_name_unique").on(table.name),
	}
});

export const warehouse = pgTable("warehouse", {
	id: serial("id").primaryKey().notNull(),
	name: varchar("name", { length: 32 }).notNull(),
	type: varchar("type", { length: 24 }).notNull(),
	description: text("description"),
	location: varchar("location", { length: 64 }).notNull(),
});

export const category = pgTable("category", {
	id: serial("id").primaryKey().notNull(),
	name: varchar("name", { length: 32 }).notNull(),
	description: text("description"),
	createdAt: timestamp("created_at", { mode: 'string' }).defaultNow().notNull(),
},
(table) => {
	return {
		categoryNameUnique: unique("category_name_unique").on(table.name),
	}
});

export const unit = pgTable("unit", {
	id: serial("id").primaryKey().notNull(),
	name: varchar("name", { length: 24 }).notNull(),
	abbreviation: varchar("abbreviation", { length: 8 }).notNull(),
},
(table) => {
	return {
		unitNameUnique: unique("unit_name_unique").on(table.name),
		unitAbbreviationUnique: unique("unit_abbreviation_unique").on(table.abbreviation),
	}
});

export const user = pgTable("user", {
	id: text("id").primaryKey().notNull(),
	name: text("name"),
	surname: text("surname"),
	username: text("username"),
	email: text("email").notNull(),
	emailVerified: timestamp("emailVerified", { mode: 'string' }),
	emailVerificationToken: text("emailVerificationToken"),
	passwordHash: text("passwordHash"),
	resetPasswordToken: text("resetPasswordToken"),
	resetPasswordTokenExpiry: timestamp("resetPasswordTokenExpiry", { mode: 'string' }),
	image: text("image"),
	user: userRole("user"),
	createdAt: timestamp("createdAt", { mode: 'string' }).defaultNow().notNull(),
},
(table) => {
	return {
		userUsernameUnique: unique("user_username_unique").on(table.username),
		userEmailUnique: unique("user_email_unique").on(table.email),
		userEmailVerificationTokenUnique: unique("user_emailVerificationToken_unique").on(table.emailVerificationToken),
		userResetPasswordTokenUnique: unique("user_resetPasswordToken_unique").on(table.resetPasswordToken),
	}
});

export const recipe = pgTable("recipe", {
	id: serial("id").primaryKey().notNull(),
	name: varchar("name", { length: 128 }).notNull(),
	description: text("description"),
	ingredients: json("ingredients"),
	instructions: text("instructions"),
	prepTime: integer("prep_time"),
	cookTime: integer("cook_time"),
	servings: integer("servings"),
	createdAt: timestamp("created_at", { mode: 'string' }).defaultNow().notNull(),
	updatedAt: timestamp("updated_at", { mode: 'string' }).defaultNow(),
});

export const vendor = pgTable("vendor", {
	id: serial("id").primaryKey().notNull(),
	name: varchar("name", { length: 128 }).notNull(),
	email: varchar("email", { length: 128 }),
	phone: varchar("phone", { length: 32 }),
	address: text("address"),
	contactPerson: varchar("contact_person", { length: 128 }),
	notes: text("notes"),
	createdAt: timestamp("created_at", { mode: 'string' }).defaultNow().notNull(),
});

export const movement = pgTable("movement", {
	id: serial("id").primaryKey().notNull(),
	itemId: integer("item_id").references(() => item.id),
	type: varchar("type", { length: 32 }).notNull(),
	quantity: integer("quantity").notNull(),
	fromWarehouse: varchar("from_warehouse", { length: 64 }),
	toWarehouse: varchar("to_warehouse", { length: 64 }),
	reason: varchar("reason", { length: 128 }),
	notes: text("notes"),
	userId: text("user_id").references(() => user.id),
	createdAt: timestamp("created_at", { mode: 'string' }).defaultNow().notNull(),
});

export const item = pgTable("item", {
	id: serial("id").primaryKey().notNull(),
	name: varchar("name", { length: 128 }).notNull(),
	category: varchar("category", { length: 64 }).notNull(),
	brand: varchar("brand", { length: 64 }).notNull(),
	barcode: varchar("barcode", { length: 64 }).notNull(),
	description: text("description"),
	sellingPrice: numeric("selling_price", { precision: 10, scale:  2 }).default('0').notNull(),
	purchasePrice: numeric("purchase_price", { precision: 10, scale:  2 }).default('0').notNull(),
	taxRate: numeric("tax_rate", { precision: 3, scale:  1 }).default('0').notNull(),
	width: numeric("width", { precision: 10, scale:  2 }).default('0').notNull(),
	height: numeric("height", { precision: 10, scale:  2 }).default('0').notNull(),
	depth: numeric("depth", { precision: 10, scale:  2 }).default('0').notNull(),
	dimensionsUnit: varchar("dimensions_unit", { length: 8 }).notNull(),
	weight: numeric("weight", { precision: 10, scale:  2 }).default('0').notNull(),
	weightUnit: varchar("weight_unit", { length: 8 }).notNull(),
	warehouse: varchar("warehouse").notNull(),
	sku: varchar("sku", { length: 128 }).notNull(),
	quantity: integer("quantity").notNull(),
	unit: varchar("unit", { length: 8 }).notNull(),
	reorderPoint: integer("reorder_point").notNull(),
	supplier: varchar("supplier", { length: 64 }).notNull(),
	notes: text("notes"),
	images: json("images").default(null),
	createdAt: timestamp("created_at", { mode: 'string' }).defaultNow().notNull(),
	updatedAt: timestamp("updated_at", { mode: 'string' }).defaultNow(),
	status: varchar("status", { length: 20 }).default('in_stock'::character varying).notNull(),
});

export const expense = pgTable("expense", {
	id: serial("id").primaryKey().notNull(),
	vendorId: integer("vendor_id").references(() => vendor.id),
	vendorName: varchar("vendor_name", { length: 128 }),
	category: varchar("category", { length: 64 }).notNull(),
	amount: numeric("amount", { precision: 10, scale:  2 }).notNull(),
	description: text("description"),
	expenseDate: timestamp("expense_date", { mode: 'string' }).notNull(),
	paymentMethod: varchar("payment_method", { length: 32 }),
	notes: text("notes"),
	createdAt: timestamp("created_at", { mode: 'string' }).defaultNow().notNull(),
});

export const purchaseOrder = pgTable("purchase_order", {
	id: serial("id").primaryKey().notNull(),
	orderNumber: varchar("order_number", { length: 64 }).notNull(),
	vendorId: integer("vendor_id").notNull().references(() => vendor.id),
	orderDate: timestamp("order_date", { mode: 'string' }).notNull(),
	expectedDelivery: timestamp("expected_delivery", { mode: 'string' }),
	status: varchar("status", { length: 32 }).default('pending'::character varying).notNull(),
	totalAmount: numeric("total_amount", { precision: 10, scale:  2 }).notNull(),
	notes: text("notes"),
	createdAt: timestamp("created_at", { mode: 'string' }).defaultNow().notNull(),
	updatedAt: timestamp("updated_at", { mode: 'string' }).defaultNow(),
},
(table) => {
	return {
		purchaseOrderOrderNumberKey: unique("purchase_order_order_number_key").on(table.orderNumber),
	}
});

export const purchaseReceive = pgTable("purchase_receive", {
	id: serial("id").primaryKey().notNull(),
	receiveNumber: varchar("receive_number", { length: 64 }).notNull(),
	purchaseOrderId: integer("purchase_order_id").references(() => purchaseOrder.id),
	receiveDate: timestamp("receive_date", { mode: 'string' }).notNull(),
	status: varchar("status", { length: 32 }).default('partial'::character varying).notNull(),
	notes: text("notes"),
	createdAt: timestamp("created_at", { mode: 'string' }).defaultNow().notNull(),
},
(table) => {
	return {
		purchaseReceiveReceiveNumberKey: unique("purchase_receive_receive_number_key").on(table.receiveNumber),
	}
});

export const verificationToken = pgTable("verificationToken", {
	identifier: text("identifier").notNull(),
	token: text("token").notNull(),
	expires: timestamp("expires", { mode: 'string' }).notNull(),
},
(table) => {
	return {
		verificationTokenIdentifierTokenPk: primaryKey({ columns: [table.identifier, table.token], name: "verificationToken_identifier_token_pk"})
	}
});

export const account = pgTable("account", {
	userId: text("userId").notNull().references(() => user.id, { onDelete: "cascade" } ),
	type: text("type").notNull(),
	provider: text("provider").notNull(),
	providerAccountId: text("providerAccountId").notNull(),
	refreshToken: text("refresh_token"),
	accessToken: text("access_token"),
	expiresAt: integer("expires_at"),
	tokenType: text("token_type"),
	scope: text("scope"),
	idToken: text("id_token"),
	sessionState: text("session_state"),
},
(table) => {
	return {
		accountProviderProviderAccountIdPk: primaryKey({ columns: [table.provider, table.providerAccountId], name: "account_provider_providerAccountId_pk"})
	}
});